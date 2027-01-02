import SwiftUI
import WebKit

@main
struct PlainMoneyApp: App {
    var body: some Scene {
        WindowGroup {
            // Only the screen edges are ignored: the view still ends where the keyboard begins,
            // so the answer at the top stays on screen while someone types.
            CalculatorView()
                .ignoresSafeArea(.container)
                .background(Color(uiColor: CalculatorView.page).ignoresSafeArea())
        }
    }
}

/// The calculators are the site's own, with the app's look and navigation (see build_web.py), bundled in web/ and served offline from the app:// scheme,
/// so absolute paths like /assets/common.js and clean links like /mortgage-calculator work as on the site.
/// The pages draw under the status bar and keep clear of it themselves (safe-area insets in app.css).
/// A link to anything not in the bundle opens in Safari.
struct CalculatorView: UIViewRepresentable {
    @Environment(\.dynamicTypeSize) private var textSize
    static let home = URL(string: "app://plainmoney/")!
    /// The page background in app.css, so there is no flash while a page loads.
    static let page = UIColor { $0.userInterfaceStyle == .dark
        ? UIColor(red: 0.039, green: 0.063, blue: 0.051, alpha: 1) : UIColor(red: 0.929, green: 0.945, blue: 0.933, alpha: 1) }

    func makeCoordinator() -> Coordinator { Coordinator() }

    func makeUIView(context: Context) -> WKWebView {
        let config = WKWebViewConfiguration()
        config.setURLSchemeHandler(BundleSchemeHandler(), forURLScheme: "app")
        let web = WKWebView(frame: .zero, configuration: config)
        web.navigationDelegate = context.coordinator
        web.allowsBackForwardNavigationGestures = true
        web.isOpaque = false
        web.backgroundColor = .clear
        web.scrollView.contentInsetAdjustmentBehavior = .never
        context.coordinator.onReady = { [weak web] in web?.load(URLRequest(url: Self.home)) }
        return web
    }

    /// SwiftUI calls this at the start and whenever the iPhone's text size changes, because the view reads textSize.
    func updateUIView(_ web: WKWebView, context: Context) {
        _ = textSize
        let scale = min(2, max(0.85, UIFontMetrics(forTextStyle: .body).scaledValue(for: 100) / 100))
        guard context.coordinator.scale != scale else { return }
        context.coordinator.scale = scale
        let script = "document.documentElement.style.setProperty('--text', '\(scale)');document.documentElement.classList.toggle('large-text', \(scale >= 1.3));"
        let scripts = web.configuration.userContentController
        scripts.removeAllUserScripts()
        scripts.addUserScript(WKUserScript(source: script, injectionTime: .atDocumentStart, forMainFrameOnly: true))
        if let start = context.coordinator.onReady { context.coordinator.onReady = nil; start() } else { web.evaluateJavaScript(script) }
    }

    final class Coordinator: NSObject, WKNavigationDelegate {
        var scale: CGFloat = 0
        /// Loads the first page, once the text size is known.
        var onReady: (() -> Void)?

        func webView(_ webView: WKWebView, decidePolicyFor action: WKNavigationAction,
                     decisionHandler: @escaping (WKNavigationActionPolicy) -> Void) {
            guard let url = action.request.url else { return decisionHandler(.cancel) }
            if url.scheme == "app" {
                if BundleSchemeHandler.file(for: url) != nil { return decisionHandler(.allow) }
                // Not bundled: show the same path on the live site.
                var parts = URLComponents(url: url, resolvingAgainstBaseURL: false)!
                parts.scheme = "https"; parts.host = "plainmoneycalc.com"
                if let live = parts.url { UIApplication.shared.open(live) }
                return decisionHandler(.cancel)
            }
            if ["http", "https", "mailto", "tel"].contains(url.scheme ?? "") {
                UIApplication.shared.open(url)
                return decisionHandler(.cancel)
            }
            decisionHandler(.allow)
        }
    }
}

final class BundleSchemeHandler: NSObject, WKURLSchemeHandler {
    static let root = Bundle.main.resourceURL!.appendingPathComponent("web", isDirectory: true)

    /// Maps /, /name and /name.html to a bundled file, the way Cloudflare serves the site.
    static func file(for url: URL) -> URL? {
        var path = url.path
        if path.isEmpty || path == "/" { path = "/index.html" }
        let fm = FileManager.default
        for candidate in [path, path + ".html"] {
            let f = root.appendingPathComponent(String(candidate.dropFirst()))
            var dir: ObjCBool = false
            if fm.fileExists(atPath: f.path, isDirectory: &dir), !dir.boolValue { return f }
        }
        return nil
    }

    static let types = ["html": "text/html", "js": "text/javascript", "css": "text/css", "svg": "image/svg+xml",
                        "png": "image/png", "woff2": "font/woff2", "json": "application/json", "ico": "image/x-icon"]

    func webView(_ webView: WKWebView, start task: WKURLSchemeTask) {
        guard let url = task.request.url else { return }
        guard let file = Self.file(for: url), let data = try? Data(contentsOf: file) else {
            let res = HTTPURLResponse(url: url, statusCode: 404, httpVersion: "HTTP/1.1", headerFields: [:])!
            task.didReceive(res); task.didReceive(Data()); task.didFinish(); return
        }
        let type = Self.types[file.pathExtension.lowercased()] ?? "application/octet-stream"
        let res = HTTPURLResponse(url: url, statusCode: 200, httpVersion: "HTTP/1.1",
                                  headerFields: ["Content-Type": type + (type.hasPrefix("text") ? "; charset=utf-8" : ""),
                                                 "Content-Length": String(data.count)])!
        task.didReceive(res)
        task.didReceive(data)
        task.didFinish()
    }

    func webView(_ webView: WKWebView, stop task: WKURLSchemeTask) {}
}
