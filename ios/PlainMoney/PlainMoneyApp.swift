import SwiftUI
import WebKit

@main
struct PlainMoneyApp: App {
    var body: some Scene {
        WindowGroup {
            CalculatorView()
                .ignoresSafeArea(edges: .bottom)
                .background(Color(red: 0.965, green: 0.973, blue: 0.969))
        }
    }
}

/// The calculators are the site's own pages, bundled in web/ and served offline from the app:// scheme,
/// so absolute paths like /assets/common.js and clean links like /mortgage-calculator work as on the site.
/// A link to anything not in the bundle (Spanish pages, other sites) opens in Safari.
struct CalculatorView: UIViewRepresentable {
    static let home = URL(string: "app://plainmoney/")!

    func makeCoordinator() -> Coordinator { Coordinator() }

    func makeUIView(context: Context) -> WKWebView {
        let config = WKWebViewConfiguration()
        config.setURLSchemeHandler(BundleSchemeHandler(), forURLScheme: "app")
        let web = WKWebView(frame: .zero, configuration: config)
        web.navigationDelegate = context.coordinator
        web.allowsBackForwardNavigationGestures = true
        web.isOpaque = false
        web.backgroundColor = .clear
        let refresh = UIRefreshControl()
        refresh.addTarget(context.coordinator, action: #selector(Coordinator.reload(_:)), for: .valueChanged)
        web.scrollView.refreshControl = refresh
        context.coordinator.webView = web
        web.load(URLRequest(url: Self.home))
        return web
    }

    func updateUIView(_ uiView: WKWebView, context: Context) {}

    final class Coordinator: NSObject, WKNavigationDelegate {
        weak var webView: WKWebView?

        @objc func reload(_ sender: UIRefreshControl) {
            webView?.reload()
            sender.endRefreshing()
        }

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
