"""Standalone articles. They are English only: build.py keeps them out of the translation pipeline."""

ARTICLES = {
    "how-to-choose-a-mortgage-calculator.html": {
        "title": "How to Choose an Online Mortgage Calculator",
        "description": "What a good mortgage calculator should include, how simple and advanced tools differ, and the mistakes that make a payment estimate too low.",
        "related": "mortgage-calculator.html",
        "published": "2026-11-19",
        "body": """<article class="prose">
<h1>How to choose an online mortgage calculator</h1>
<p class="lede">Most mortgage calculators give you a number in seconds. The question is whether that number is close to what you will actually pay each month.</p>

<p>A mortgage calculator is only as useful as what it counts. A tool that shows principal and interest alone can leave out several hundred dollars a month in property tax, insurance and mortgage insurance. This guide covers what to look for, how simple and advanced calculators differ, what to have ready before you start, and the mistakes that make estimates come out too low.</p>

<h2>What a mortgage calculator does</h2>
<p>At its simplest, you enter a home price, a down payment, an interest rate and a loan term, and the calculator returns a monthly payment. That payment comes from the standard amortization formula, which spreads the loan and its interest into equal monthly installments.</p>
<p>More detailed calculators add the costs most lenders collect with the payment: property tax, homeowners insurance, private mortgage insurance (PMI) when you put down less than 20%, and HOA dues. Some also show how each payment splits between principal and interest over the life of the loan, or let you pick a loan type and enter a credit score.</p>

<h2>Simple and advanced calculators</h2>
<p>A simple calculator is fine for a first look, when you only want to know whether a price range is realistic. Once you are comparing homes or talking to lenders, you need one that shows the full monthly cost.</p>
<div class="table-scroll"><table>
<thead><tr><th>Feature</th><th>Simple calculator</th><th>Advanced calculator</th></tr></thead>
<tbody>
<tr><td>Home price and down payment</td><td>Yes</td><td>Yes</td></tr>
<tr><td>Loan term and loan type</td><td>Term only, or fixed</td><td>Yes</td></tr>
<tr><td>Property tax and insurance</td><td>No</td><td>Yes</td></tr>
<tr><td>PMI and HOA dues</td><td>No</td><td>Yes</td></tr>
<tr><td>Credit score</td><td>No</td><td>Sometimes</td></tr>
<tr><td>Result</td><td>Monthly principal and interest</td><td>Full monthly payment with a breakdown and schedule</td></tr>
</tbody></table></div>

<h2>What to look for</h2>
<h3>The full monthly payment</h3>
<p>This matters more than anything else on the list. Property tax, homeowners insurance and PMI are part of what leaves your bank account each month, so a calculator that skips them understates your payment. Check that each cost has its own field and that the result shows how much each one adds.</p>
<h3>Inputs you can change</h3>
<p>You should be able to edit every number: the price, the down payment, the rate, the term and the yearly costs. Default values are a starting point, not your situation. A good calculator also updates as you type, so you can see how a bigger down payment or a shorter term changes the result without starting over.</p>
<h3>A breakdown over time</h3>
<p>An amortization schedule shows how much of each year's payments goes to interest and how much to the loan balance, and how much interest you pay in total. It is the clearest way to compare a 15-year loan with a 30-year one, or to see when PMI would drop off.</p>
<h3>Affordability, not just payment</h3>
<p>A payment calculator tells you what a given house costs per month. An affordability calculator works the other way, starting from your income and debts and estimating the price you can carry. Lenders look at your debt-to-income ratio, so it helps to check both.</p>
<h3>Easy to use on any device</h3>
<p>Labels should be clear, fields should explain what they want (yearly or monthly, percent or dollars), and the page should work on a phone as well as a laptop. You will probably run numbers while looking at listings, often away from a desk.</p>
<h3>No sign-up</h3>
<p>You should not have to give an email address or phone number to see a payment estimate. If a calculator asks for contact details before showing a result, it is usually collecting leads for lenders.</p>

<h2>Get your numbers ready first</h2>
<p>An estimate is only as good as what you type in. Before you start, gather your gross monthly income, your monthly debt payments (car loans, student loans, credit card minimums), the cash you can put down, and an interest rate. A rate quote from a lender is better than a national average, because your credit score and loan type change the rate you are offered. If you know the property tax rate for the area or have an insurance quote, use those too.</p>
<p>Think about what you want from the loan as well. A shorter term means higher payments and much less total interest. A longer term keeps the monthly amount lower. Running both is the fastest way to see the tradeoff.</p>

<h2>A worked example</h2>
<p>Take a $425,000 home in Texas with a 30-year fixed rate of 6.5%, property tax of 1.58% a year and $1,800 a year for insurance.</p>
<p>With 20% down, the loan is $340,000. Principal and interest come to about $2,149 a month. Add $560 for property tax and $150 for insurance, and the full payment is about $2,859. A calculator that shows only principal and interest would put it about $710 too low.</p>
<p>With 10% down, the loan is $382,500 and principal and interest rise to about $2,418. PMI at 0.5% a year adds about $159, so the full payment is about $3,287, roughly $428 more than with 20% down. If the rate is 7% instead of 6.5%, principal and interest go up by another $127 or so.</p>
<p>These figures come from the <a href="mortgage-calculator.html">mortgage calculator</a> on this site, which you can use to run the same numbers with your own price, rate and costs.</p>

<h2>Common mistakes</h2>
<h3>Counting only principal and interest</h3>
<p>As the example shows, leaving out tax, insurance and PMI can understate the payment by hundreds of dollars. Use a calculator that includes them, and replace the defaults with local figures when you have them.</p>
<h3>Using an old rate</h3>
<p>Mortgage rates move, and so does your own situation. An estimate from three months ago may no longer be right. Run the numbers again when rates change, when you get a new quote, or when your income or debts change.</p>
<h3>Forgetting when PMI ends</h3>
<p>On a conventional loan, PMI usually comes off once you reach 20% equity. A calculator that keeps charging it for the whole loan overstates your total cost, and one that ignores it understates the first years.</p>
<h3>Treating the estimate as an offer</h3>
<p>A calculator gives a planning number. Your lender's Loan Estimate is the document that shows the actual rate, fees and payment, so use the calculator to prepare and compare, then check the figures against what lenders send you.</p>

<h2>Tools that go with a mortgage calculator</h2>
<p>A <a href="home-affordability-calculator.html">home affordability calculator</a> starts from your income and debts and estimates the price range you can afford. A <a href="debt-to-income-calculator.html">debt-to-income calculator</a> shows the ratio lenders check before approving a loan. If you already own a home, a refinance calculator compares your current loan with a new one, and the better ones let you include closing costs so you can see how long it takes to break even.</p>

<h2>After you choose</h2>
<p>Start with your real numbers and save a baseline result. Then change one thing at a time: the down payment, the term, the rate, the price. Watching each change on its own shows which choices matter most for your budget. When you are ready to talk to lenders, you will know what monthly payment you are comfortable with and can compare their offers against it.</p>

<h2>Frequently asked questions</h2>
<div class="faq">
{faq}
</div>
<p class="note">Last reviewed: November 2026. This guide is general information, not financial advice.</p>
</article>""",
        "faq": [
            ("What should a good mortgage calculator include?",
             "At a minimum: home price, down payment, interest rate and loan term, plus fields for property tax, homeowners insurance, PMI and HOA dues. A breakdown of the payment and an amortization schedule make the result much easier to understand."),
            ("What is the difference between a simple and an advanced mortgage calculator?",
             "A simple calculator returns principal and interest from the price, down payment, rate and term. An advanced one adds taxes, insurance, PMI and HOA dues, and may let you choose a loan type or enter a credit score, so it shows the full monthly payment."),
            ("Why does my lender's payment differ from the calculator?",
             "Lenders use your actual rate, which depends on your credit score and loan type, plus local tax and insurance figures and their own fees. A calculator is only as close as the numbers you enter, so use a rate quote and local costs when you can."),
            ("What is the most common mistake people make with mortgage calculators?",
             "Looking only at principal and interest. Property tax, homeowners insurance and PMI can add several hundred dollars a month, so an estimate without them comes out too low."),
            ("When should I start using a mortgage calculator?",
             "Before you start looking at homes. Knowing the payment for different prices and down payments early helps you set a budget, decide how much to save, and compare lender offers when they arrive."),
        ],
    },
    "how-much-house-can-i-afford-on-my-salary.html": {
        "title": "How Much House Can I Afford on My Salary? A 2026 Table",
        "description": "The home price the 28/36 rule allows at salaries from $40,000 to $200,000, and how debts, interest rates and the down payment move that number up or down.",
        "related": "home-affordability-calculator.html",
        "published": "2026-11-24",
        "body": """<article class="prose">
<h1>How much house can I afford on my salary?</h1>
<p class="lede">Lenders do not look at the price of the house first. They look at how much of your income the monthly payment would take, and work backward from there.</p>

<p>The rule most lenders start with is called 28/36. Your housing payment, meaning principal, interest, property tax, insurance and mortgage insurance, should stay under 28% of your gross monthly income. All of your debt payments together, housing included, should stay under 36%. Whichever limit is lower decides how big a payment you qualify for, and the payment decides the price.</p>
<p>We ran that rule through our <a href="home-affordability-calculator.html">home affordability calculator</a> for a range of salaries. The table below is the result, followed by what changes it the most.</p>

<h2>The assumptions behind the table</h2>
<p>Every figure below uses the same starting point, so you can compare rows. It is a 30-year fixed loan at 6.5%, 10% down, property tax of 1.1% of the price a year, homeowners insurance of $1,800 a year and private mortgage insurance at 0.5% of the loan a year. We also assumed $400 a month of other debt, roughly a car payment or a student loan, because few buyers have none.</p>

<h2>Home price by salary</h2>
<div class="table-scroll"><table>
<thead><tr><th>Gross salary</th><th>Max housing payment</th><th>Home price</th><th>Which limit applies</th></tr></thead>
<tbody>
<tr><td>$40,000</td><td>$800</td><td>$93,000</td><td>36% (total debt)</td></tr>
<tr><td>$50,000</td><td>$1,100</td><td>$136,000</td><td>36% (total debt)</td></tr>
<tr><td>$60,000</td><td>$1,400</td><td>$179,000</td><td>36% (total debt)</td></tr>
<tr><td>$75,000</td><td>$1,750</td><td>$229,000</td><td>28% (housing)</td></tr>
<tr><td>$90,000</td><td>$2,100</td><td>$279,000</td><td>28% (housing)</td></tr>
<tr><td>$100,000</td><td>$2,333</td><td>$313,000</td><td>28% (housing)</td></tr>
<tr><td>$125,000</td><td>$2,917</td><td>$396,000</td><td>28% (housing)</td></tr>
<tr><td>$150,000</td><td>$3,500</td><td>$480,000</td><td>28% (housing)</td></tr>
<tr><td>$175,000</td><td>$4,083</td><td>$563,000</td><td>28% (housing)</td></tr>
<tr><td>$200,000</td><td>$4,667</td><td>$647,000</td><td>28% (housing)</td></tr>
</tbody></table></div>
<p>A rough shortcut falls out of the table: with these rates and costs, the price works out to a little over three times salary once income passes about $75,000. Below that, the $400 of other debt eats a bigger share of income, and the 36% limit pulls the price down faster. At $40,000 a year, that one car payment takes 12% of gross income before housing is counted at all.</p>

<h2>Debts cut the price faster than most people expect</h2>
<p>Here is the same calculation at an $80,000 salary, changing only the monthly debt payments.</p>
<div class="table-scroll"><table>
<thead><tr><th>Other monthly debts</th><th>Home price</th></tr></thead>
<tbody>
<tr><td>$0</td><td>$246,000</td></tr>
<tr><td>$300</td><td>$246,000</td></tr>
<tr><td>$600</td><td>$236,000</td></tr>
<tr><td>$900</td><td>$193,000</td></tr>
<tr><td>$1,200</td><td>$150,000</td></tr>
</tbody></table></div>
<p>Up to about $530 a month, debts make no difference, because the 28% housing limit is the tighter one. Past that point every extra $100 of monthly payments removes about $14,000 from the price you qualify for. Paying off a $350 car loan before applying can be worth more than saving another $10,000 for the down payment.</p>

<h2>What a rate change does</h2>
<p>At a $100,000 salary with the same debts and down payment:</p>
<div class="table-scroll"><table>
<thead><tr><th>Interest rate</th><th>Home price</th></tr></thead>
<tbody>
<tr><td>5.5%</td><td>$341,000</td></tr>
<tr><td>6.0%</td><td>$326,000</td></tr>
<tr><td>6.5%</td><td>$313,000</td></tr>
<tr><td>7.0%</td><td>$300,000</td></tr>
<tr><td>7.5%</td><td>$288,000</td></tr>
</tbody></table></div>
<p>Each full point of interest moves the price by roughly $26,000, about 8%. A better credit score, a rate quote from more than one lender and, sometimes, paying for discount points all show up here.</p>

<h2>What the down payment changes</h2>
<p>Still at $100,000 a year:</p>
<div class="table-scroll"><table>
<thead><tr><th>Down payment</th><th>Home price</th><th>Cash needed for the down payment</th></tr></thead>
<tbody>
<tr><td>3.5%</td><td>$294,000</td><td>$10,300</td></tr>
<tr><td>5%</td><td>$298,000</td><td>$14,900</td></tr>
<tr><td>10%</td><td>$313,000</td><td>$31,300</td></tr>
<tr><td>20%</td><td>$366,000</td><td>$73,100</td></tr>
</tbody></table></div>
<p>Going from 3.5% to 10% down only adds about $19,000 to the price, because the payment limit stays the same. The jump at 20% is bigger because mortgage insurance disappears, which frees up about $120 a month for principal and interest. Remember that closing costs, usually 2% to 5% of the loan, come on top of the down payment. FHA loans, the usual route for 3.5% down, also charge an upfront mortgage insurance premium of 1.75% of the loan, which is normally added to the balance.</p>

<h2>When the 28/36 rule is too strict, or not strict enough</h2>
<p>Many lenders approve higher ratios. Conventional loans often go to a 45% total debt ratio and FHA loans can go higher with strong credit or savings, which is why the calculator also offers a 31/43 option. Approval is a ceiling, though, not advice. The 28/36 rule leaves room for things a lender does not count: childcare, retirement saving, commuting and the 1% to 2% of the home's value a year that maintenance tends to cost.</p>
<p>Property tax matters as much as the rate in some places. The table uses 1.1%, close to the national average. In New Jersey or Illinois, where effective rates run above 2%, the same salary buys noticeably less. In Hawaii or Alabama, where they are well under 1%, it buys more. The calculator fills in your state's average when you pick it.</p>

<h2>Run it for yourself</h2>
<p>The figures here are a starting point. Put in your own income, debts, savings and a real rate quote in the <a href="home-affordability-calculator.html">home affordability calculator</a>, then check the payment on a specific listing with the <a href="mortgage-calculator.html">mortgage calculator</a>. If debts are what holds you back, the <a href="debt-to-income-calculator.html">debt-to-income calculator</a> shows how much each one counts.</p>

<h2>Frequently asked questions</h2>
<div class="faq">
{faq}
</div>
<p class="note">Last reviewed: November 2026. Figures are estimates for planning, not a loan offer or financial advice.</p>
</article>""",
        "faq": [
            ("How much house can I afford on a $100,000 salary?",
             "About $313,000 with 10% down, a 6.5% rate, average property tax and insurance and $400 a month of other debt. That keeps the full housing payment near $2,333, or 28% of gross income. Less debt or a lower rate raises the figure; higher local taxes lower it."),
            ("What is the 28/36 rule?",
             "A lending guideline that keeps housing costs under 28% of gross monthly income and all debt payments, housing included, under 36%. The lower of the two limits sets the largest payment, and so the largest price, a lender is comfortable with."),
            ("Does the 28/36 rule use gross or take-home pay?",
             "Gross pay, before taxes and deductions. That is why the payment it allows can feel tight on a take-home budget, especially with high state taxes or large 401(k) contributions."),
            ("Is it better to pay off debt or save a bigger down payment?",
             "If your debts are above the point where the 36% limit applies, paying them off usually raises the price you qualify for more than the same money added to the down payment. Below that point, extra down payment helps more, especially if it gets you to 20% and removes mortgage insurance."),
            ("Why is the price so low at $40,000 to $60,000 a year?",
             "At lower incomes a fixed debt like a $400 car payment takes a larger share of income, so the 36% total debt limit is reached before the 28% housing limit. Property tax and insurance also take a fixed bite out of a smaller payment."),
        ],
    },
    "how-long-to-pay-off-credit-card-debt.html": {
        "title": "How Long Does It Take to Pay Off Credit Card Debt?",
        "description": "Payoff times and total interest for $2,000 to $20,000 of card debt at 22% APR, paying the minimum or a fixed amount, plus what a balance transfer saves.",
        "related": "credit-card-payoff-calculator.html",
        "published": "2026-11-24",
        "body": """<article class="prose">
<h1>How long does it take to pay off credit card debt?</h1>
<p class="lede">Paying only the minimum keeps a card in good standing, but it is designed to take a very long time. A fixed monthly amount changes the picture completely.</p>

<p>Your statement already shows one version of this answer, in the box that says how long payoff takes at the minimum. What it does not show is how fast the number drops when you pay a little more. We ran the same balances through our <a href="credit-card-payoff-calculator.html">credit card payoff calculator</a> at several payment levels to show both.</p>

<h2>The assumptions</h2>
<p>All examples use a 22% APR, close to the average the Federal Reserve reports for card accounts that are charged interest. The minimum payment follows a formula many large issuers use: 1% of the balance plus that month's interest, with a floor of $25. Your card's formula may differ, so check the minimum payment section of your cardholder agreement. We also assume no new purchases go on the card while you pay it down.</p>

<h2>Payoff time and interest by balance</h2>
<div class="table-scroll"><table>
<thead><tr><th>Balance</th><th>Minimum payment only</th><th>$200 a month</th><th>$300 a month</th><th>$500 a month</th></tr></thead>
<tbody>
<tr><td>$2,000</td><td>11 yr 7 mo, $2,600 interest</td><td>12 mo, $230</td><td>8 mo, $153</td><td>5 mo, $97</td></tr>
<tr><td>$5,000</td><td>19 yr 2 mo, $8,100</td><td>2 yr 10 mo, $1,750</td><td>1 yr 9 mo, $1,022</td><td>1 yr, $574</td></tr>
<tr><td>$10,000</td><td>24 yr 11 mo, $17,266</td><td>11 yr 5 mo, $17,356</td><td>4 yr 4 mo, $5,596</td><td>2 yr 2 mo, $2,571</td></tr>
<tr><td>$20,000</td><td>30 yr 8 mo, $35,600</td><td>Never</td><td>Never</td><td>6 yr 1 mo, $16,378</td></tr>
</tbody></table></div>
<p>Two things stand out. At the minimum, the interest on a $5,000 balance ends up larger than the balance itself. And on a $20,000 balance, $200 or $300 a month never pays it off, because the interest alone is about $367 a month at 22%. Any payment below the monthly interest lets the balance grow.</p>

<h2>Why the minimum takes so long</h2>
<p>The minimum is a percentage of what you owe, so it shrinks as the balance shrinks. On $5,000 the first minimum is about $142. A year later it is about $127, and three years in it is about $100, with almost two thirds of that still going to interest. The payment keeps stepping down, so the balance never falls as fast as it did in the first month.</p>
<p>The simplest fix is to keep paying that first minimum as a fixed amount. Paying $142 every month on the same $5,000 clears it in 4 years and 10 months with about $3,100 of interest, instead of 19 years and $8,100. On $10,000, a fixed $283 does it in the same 4 years and 10 months for about $6,300 of interest. You do not need a bigger budget, only a payment that stops shrinking.</p>

<h2>How much the APR matters</h2>
<p>For a $5,000 balance paid at $200 a month:</p>
<div class="table-scroll"><table>
<thead><tr><th>APR</th><th>Time to pay off</th><th>Total interest</th></tr></thead>
<tbody>
<tr><td>0%</td><td>2 yr 1 mo</td><td>$0</td></tr>
<tr><td>15%</td><td>2 yr 7 mo</td><td>$1,033</td></tr>
<tr><td>20%</td><td>2 yr 9 mo</td><td>$1,522</td></tr>
<tr><td>25%</td><td>3 yr</td><td>$2,137</td></tr>
<tr><td>29.99%</td><td>3 yr 4 mo</td><td>$2,943</td></tr>
</tbody></table></div>
<p>It is worth calling your issuer and asking for a lower rate, particularly if you have paid on time for a year or more. A few points off the APR saves a few hundred dollars here, more on a larger balance.</p>

<h2>Does a balance transfer help?</h2>
<p>A balance transfer card moves the debt to a 0% introductory rate for a set period, usually 12 to 21 months, in exchange for a fee, usually 3% to 5% of the amount moved. Take the same $5,000 with a 3% fee ($150) and an 18-month 0% period, still paying $200 a month. After 18 months, $1,550 is left. If the rate then goes to 22%, the rest is gone nine months later with about $138 of interest. Total cost: roughly $290, against $1,750 on the original card, and seven months sooner.</p>
<p>The catch is discipline. It only works if the old card does not fill up again, and if you plan to finish, or nearly finish, before the intro period ends. Check whether the transfer fee and the rate after the intro period make the numbers work for your balance before you apply.</p>

<h2>Which card to pay first</h2>
<p>If you carry balances on several cards, pay the minimum on all of them and put every extra dollar on one. Paying the highest APR first, often called the avalanche method, costs the least interest. Paying the smallest balance first, the snowball method, clears whole accounts sooner, which some people find easier to stick with. The difference in interest is often smaller than the difference between sticking with a plan and dropping it, so pick the one you will keep doing.</p>

<h2>Run your own numbers</h2>
<p>Enter your balance, APR and payment in the <a href="credit-card-payoff-calculator.html">credit card payoff calculator</a>. It shows the payoff date, the total interest, the payment needed to be debt-free by a date you choose, and how much a bigger payment saves. If you are thinking about consolidating with a loan instead, compare the cost in the <a href="personal-loan-calculator.html">personal loan calculator</a>, including any origination fee.</p>

<h2>Frequently asked questions</h2>
<div class="faq">
{faq}
</div>
<p class="note">Last reviewed: November 2026. Figures are estimates for planning, not financial advice.</p>
</article>""",
        "faq": [
            ("How long does it take to pay off $5,000 on a credit card?",
             "At 22% APR, about 19 years with only the minimum payment, about 2 years and 10 months at $200 a month and about a year at $500 a month. Interest ranges from about $8,100 at the minimum to under $600 at $500 a month."),
            ("Why does my balance barely go down when I pay the minimum?",
             "Most of a minimum payment covers that month's interest. On a 22% card, interest is about 1.8% of the balance each month, and a common minimum is only 1% of the balance on top of that, so principal falls slowly."),
            ("What happens if my payment is less than the interest?",
             "The unpaid interest is added to the balance, so you owe more each month even though you are paying. On $20,000 at 22%, any payment below about $367 a month never pays the card off."),
            ("Is a balance transfer worth the fee?",
             "Usually, if you can pay most of the balance during the 0% period. On $5,000 paid at $200 a month, a 3% fee and 18 months at 0% cost about $290 in total, against about $1,750 of interest on a 22% card."),
            ("Should I pay off the highest interest or the smallest balance first?",
             "The highest interest rate first saves the most money. The smallest balance first closes accounts sooner and can be easier to keep going. Either works if you keep paying the extra amount every month."),
        ],
    },
    "how-long-should-a-car-loan-be.html": {
        "title": "How Long Should a Car Loan Be? 36 to 84 Months Compared",
        "description": "Monthly payment, total interest and how long you owe more than the car is worth on a $30,000 auto loan at 36, 48, 60, 72 and 84 months.",
        "related": "auto-loan-calculator.html",
        "published": "2026-11-24",
        "body": """<article class="prose">
<h1>How long should a car loan be?</h1>
<p class="lede">A longer loan makes the monthly payment smaller. It also makes the car cost more and keeps you owing more than it is worth for longer. The question is how much of each you are trading.</p>

<p>Dealers rarely start with the loan term. They start with the payment you want, then find a term that reaches it. That is why 72 and 84 month loans have become an ordinary part of buying a car. We ran one loan through the same formula our <a href="auto-loan-calculator.html">auto loan calculator</a> uses, at every common term, to show what the extra years actually cost.</p>

<h2>The assumptions</h2>
<p>Every example uses $30,000 borrowed at a 7% APR, with equal monthly payments and no prepayment penalty. That amount is meant to cover the car plus the sales tax and fees that are often rolled into the loan. Your own rate depends on your credit, the lender, whether the car is new or used and the term itself, so treat 7% as a round number for comparison, not a forecast.</p>

<h2>Payment and interest by loan term</h2>
<div class="table-scroll"><table>
<thead><tr><th>Term</th><th>Payment</th><th>Total interest</th><th>Owed after 3 years</th></tr></thead>
<tbody>
<tr><td>36 months</td><td>$926</td><td>$3,347</td><td>$0</td></tr>
<tr><td>48 months</td><td>$718</td><td>$4,483</td><td>$8,302</td></tr>
<tr><td>60 months</td><td>$594</td><td>$5,642</td><td>$13,268</td></tr>
<tr><td>72 months</td><td>$511</td><td>$6,826</td><td>$16,565</td></tr>
<tr><td>84 months</td><td>$453</td><td>$8,034</td><td>$18,908</td></tr>
</tbody></table></div>
<p>Going from 60 to 84 months lowers the payment by $141 a month and adds about $2,400 of interest. That is the visible cost. The last column shows a less visible one. Three years in, the 84-month borrower still owes almost $19,000, about $5,600 more than the 60-month borrower, on a car that is now three years old.</p>
<p>The payment savings also shrink as the term grows. Stretching from 36 to 48 months saves $208 a month. Stretching from 72 to 84 saves only $59, while still adding more than $1,200 of interest.</p>

<h2>Longer terms often come with higher rates</h2>
<p>The table above gives every term the same 7% rate, which flatters the long loans. Many lenders charge more for longer terms because the loan carries more risk for them. Here is what happens if the 72-month loan costs one point more and the 84-month loan two points more, a spread we picked for illustration.</p>
<div class="table-scroll"><table>
<thead><tr><th>Term and rate</th><th>Monthly payment</th><th>Total interest</th></tr></thead>
<tbody>
<tr><td>60 months at 7%</td><td>$594</td><td>$5,642</td></tr>
<tr><td>72 months at 8%</td><td>$526</td><td>$7,872</td></tr>
<tr><td>84 months at 9%</td><td>$483</td><td>$10,544</td></tr>
</tbody></table></div>
<p>With a higher rate the 84-month loan almost doubles the interest of the 60-month one, and the payment is only $111 lower. Ask each lender for a quote at two or three terms, not just the one you think you want, so you can see whether they price the terms differently.</p>
<p>The rate matters more on a long loan, too. At 5%, the 84-month version of this loan costs $5,617 in interest. At 12%, which borrowers with weaker credit can see, it costs $14,485, against $10,040 for 60 months at the same rate.</p>

<h2>How long you stay underwater</h2>
<p>Being underwater, or upside down, means you owe more on the loan than the car would sell for. It does not matter while you keep the car and keep paying. It matters a great deal if the car is totaled, stolen or needs to be sold early, because the insurance check or the sale price may not cover the loan. Any shortfall is still yours to pay, or it gets rolled into the next loan.</p>
<p>To see how term affects this, we assumed a car worth $28,000, with the other $2,000 of the loan being tax and fees and nothing put down. We then assumed it loses 20% of its value in the first year and 15% a year after that. Real depreciation varies a lot by model and mileage, so take these as an illustration, not a prediction for your car.</p>
<div class="table-scroll"><table>
<thead><tr><th>End of year</th><th>Car value</th><th>Owed, 60 months</th><th>Owed, 72 months</th><th>Owed, 84 months</th></tr></thead>
<tbody>
<tr><td>1</td><td>$22,400</td><td>$24,807</td><td>$25,830</td><td>$26,558</td></tr>
<tr><td>2</td><td>$19,040</td><td>$19,239</td><td>$21,359</td><td>$22,866</td></tr>
<tr><td>3</td><td>$16,184</td><td>$13,268</td><td>$16,565</td><td>$18,908</td></tr>
<tr><td>4</td><td>$13,756</td><td>$6,865</td><td>$11,424</td><td>$14,664</td></tr>
<tr><td>5</td><td>$11,693</td><td>$0</td><td>$5,911</td><td>$10,113</td></tr>
</tbody></table></div>
<p>Under these assumptions the 60-month loan climbs above water after about 2 years. The 72-month loan takes a little over 3 years and the 84-month loan almost 4 and a half. A 48-month loan, not shown in the table, gets there in about 15 months. A down payment of 10% to 20% shortens all of these, because you start with some equity instead of a gap.</p>
<p>If you do take a long loan with little down, GAP coverage pays the difference between the insurance payout and the loan balance after a total loss. Dealers often add it to the loan. Your own auto insurer or credit union may sell it for less, so compare before you sign.</p>

<h2>Turning the question around: what the payment buys</h2>
<p>Most people shop with a monthly budget in mind. Here is how much you could borrow for $550 a month at 7%, depending on the term.</p>
<div class="table-scroll"><table>
<thead><tr><th>Term</th><th>Amount you can borrow</th><th>Interest you pay</th></tr></thead>
<tbody>
<tr><td>36 months</td><td>$17,813</td><td>$1,987</td></tr>
<tr><td>48 months</td><td>$22,968</td><td>$3,432</td></tr>
<tr><td>60 months</td><td>$27,776</td><td>$5,224</td></tr>
<tr><td>72 months</td><td>$32,260</td><td>$7,340</td></tr>
<tr><td>84 months</td><td>$36,442</td><td>$9,758</td></tr>
</tbody></table></div>
<p>This is how a $550 payment ends up on a car that costs twice as much as the 36-month figure. The same payment for longer reaches a bigger loan, and a bigger loan on a longer term pays the most interest of all. Settling the price of the car first, and only then talking about financing, keeps the term from being used to make an expensive car look affordable. The Consumer Financial Protection Bureau makes a similar point in its auto loan guides: compare the total cost of the loan, not only the monthly payment.</p>

<h2>A middle path: a longer term, paid like a shorter one</h2>
<p>Some buyers take a longer term for the lower required payment, as a cushion in case money gets tight, and then pay more each month. On the 72-month loan above, paying $100 a month over the required $511 clears it in 58 months with $5,444 of interest, about $1,380 less than paying the minimum. That is close to what the 60-month loan costs.</p>
<p>This only works if you actually make the extra payments and the lender applies them to principal. Check that the loan has no prepayment penalty, and if the lender offers a lower rate for the shorter term, the shorter term is usually still the better deal.</p>

<h2>The new car loan interest deduction</h2>
<p>For tax years 2025 through 2028, federal law lets many buyers deduct interest on a loan for a new car, SUV, van, pickup or motorcycle whose final assembly took place in the United States. According to the IRS, the deduction is capped at $10,000 a year, phases out for modified adjusted gross income above $100,000 ($200,000 on a joint return), and is available whether or not you itemize. Used cars and leases do not qualify.</p>
<p>It helps, but it does not change the math much. In the first year of the 60-month loan above you would pay about $1,935 of interest. In the 22% tax bracket that deduction is worth roughly $426. Paying more interest to get a bigger deduction still leaves you paying more. Check the IRS rules for your vehicle and income before counting on it.</p>

<h2>So how long should it be?</h2>
<p>If the payment fits your budget at 48 or 60 months, that range usually balances the payment against interest and the time spent underwater. Going beyond 60 months makes sense mainly when the rate is low, you put a solid amount down and you plan to keep the car well past the end of the loan. If 84 months is the only way the payment works, the problem is usually the price of the car rather than the term.</p>
<p>Try your own numbers in the <a href="auto-loan-calculator.html">auto loan calculator</a>, which shows every term from 36 to 84 months side by side. To see how a car payment fits with your other debts, run it through the <a href="debt-to-income-calculator.html">debt-to-income calculator</a>, and if you are deciding between a car loan and saving up first, the <a href="savings-goal-calculator.html">savings goal calculator</a> shows how long that would take.</p>

<h2>Frequently asked questions</h2>
<div class="faq">
{faq}
</div>
<p class="note">Last reviewed: November 2026. Figures are estimates for planning, not a loan offer or financial advice.</p>
</article>""",
        "faq": [
            ("Is a 72-month car loan a bad idea?",
             "Not always, but it is expensive. On $30,000 at 7%, a 72-month loan costs about $1,180 more in interest than 60 months and keeps you owing more than a typical car is worth for about a year longer. It is more reasonable with a low rate, a solid down payment and a plan to keep the car for many years."),
            ("How much does an 84-month car loan cost compared with 60 months?",
             "At 7% on $30,000, the payment drops from $594 to $453, and interest rises from $5,642 to $8,034. If the lender charges 9% for 84 months, interest reaches $10,544."),
            ("What is the most common car loan length?",
             "Five and six year loans are common for new cars, and many lenders also offer seven years. A common term is not the same as a good one, so compare the total interest at two or three terms before choosing."),
            ("Can I pay off a car loan early?",
             "Most auto loans let you pay early without a penalty, but check your contract. Extra payments that go to principal cut the interest. Paying $100 a month extra on a $30,000, 72-month loan at 7% finishes it 14 months early and saves about $1,380."),
            ("How do I avoid being upside down on a car loan?",
             "Put at least 10% to 20% down, avoid rolling old loan balances into the new one, choose a shorter term and pick a car that holds its value. If you still start with a gap, GAP coverage protects you if the car is totaled."),
        ],
    },
    "how-much-should-i-contribute-to-my-401k.html": {
        "title": "How Much Should I Contribute to My 401(k)? 3% to 15% Compared",
        "description": "What contributing 3%, 6%, 10% or 15% of pay to a 401(k) could grow to by 67, what it costs per paycheck, and how much starting age and returns change the result.",
        "related": "401k-calculator.html",
        "published": "2026-11-27",
        "body": """<article class="prose">
<h1>How much should I contribute to my 401(k)?</h1>
<p class="lede">The percent you pick on your enrollment form is one of the few money decisions that keeps working for decades without any further effort. Small differences in that number turn into large differences at retirement.</p>

<p>Many people choose a contribution rate once, often whatever the plan suggested at sign-up, and never look at it again. To show what that choice is worth, we ran the same worker through the formula our <a href="401k-calculator.html">401(k) calculator</a> uses at every common contribution rate, then looked at what it costs per paycheck and what happens if you start later or the market does worse than hoped.</p>

<h2>The assumptions</h2>
<p>Our example worker is 30 years old, earns $60,000 a year, gets a 3% raise every year and plans to retire at 67. They start with nothing in the account. Their employer matches 50 cents on the dollar up to 6% of pay, a common formula, so contributing 6% brings in another 3%.</p>
<p>We assume a 6% average yearly return after fund fees. That is a middle-of-the-road planning figure for a diversified mix of stock and bond funds, not a promise. Contributions are spread through the year, so each year's deposits earn about half a year of growth, as in the calculator. Every balance is shown in future dollars and also in today's dollars, using 2.5% yearly inflation. The 2026 IRS limits are applied, though none of the examples reaches them.</p>

<h2>What each contribution rate grows to</h2>
<div class="table-scroll"><table>
<thead><tr><th>You contribute</th><th>Your deposits</th><th>Employer match</th><th>Balance at 67</th><th>In today's dollars</th></tr></thead>
<tbody>
<tr><td>3%</td><td>$119,114</td><td>$59,557</td><td>$523,835</td><td>$210,093</td></tr>
<tr><td>4%</td><td>$158,818</td><td>$79,409</td><td>$698,446</td><td>$280,124</td></tr>
<tr><td>6%</td><td>$238,227</td><td>$119,114</td><td>$1,047,670</td><td>$420,186</td></tr>
<tr><td>8%</td><td>$317,636</td><td>$119,114</td><td>$1,280,485</td><td>$513,560</td></tr>
<tr><td>10%</td><td>$397,045</td><td>$119,114</td><td>$1,513,300</td><td>$606,935</td></tr>
<tr><td>12%</td><td>$476,454</td><td>$119,114</td><td>$1,746,116</td><td>$700,310</td></tr>
<tr><td>15%</td><td>$595,568</td><td>$119,114</td><td>$2,095,339</td><td>$840,371</td></tr>
</tbody></table></div>
<p>The jump from 3% to 6% is the largest in the table. It doubles the balance, from about $524,000 to about $1.05 million, because it doubles both your deposits and your employer's. Above 6% the match stops growing, so each extra point adds roughly $116,000 instead of the $175,000 or so that each point below 6% adds.</p>
<p>The million-dollar figures look large partly because they are 37 years away. Our worker's salary also grows, to about $174,000 in the final year. The right-hand column is the fairer comparison: a 10% saver ends up with about $607,000 of today's buying power, or roughly 8.7 times their final salary.</p>

<h2>Get the full match first</h2>
<p>If there is one rule nearly everyone agrees on, it is to contribute at least enough to collect the whole employer match. In our example the worker who stays at 3% gives up about $59,600 of matching money over their career, and moving up to 6% leaves them about $524,000 ahead at 67, counting their own extra deposits and the growth on both. No investment choice reliably makes up for skipping an instant 50% return on part of your pay.</p>
<p>Match formulas differ. Some employers match dollar for dollar up to 3% or 4%, others 50% up to 6% or 8%, and some add a flat contribution whether you save or not. Your plan's summary plan description spells out the formula and any vesting schedule, which decides how much of the match you keep if you leave early.</p>

<h2>What it costs you per paycheck</h2>
<p>A traditional 401(k) contribution comes out before federal income tax, so your take-home pay drops by less than the amount you save. Here is what each rate costs on $60,000 a year paid every two weeks, before any state tax effect.</p>
<div class="table-scroll"><table>
<thead><tr><th>You contribute</th><th>Saved per paycheck</th><th>Take-home drop, 12% bracket</th><th>Take-home drop, 22% bracket</th></tr></thead>
<tbody>
<tr><td>3%</td><td>$69</td><td>$61</td><td>$54</td></tr>
<tr><td>6%</td><td>$138</td><td>$122</td><td>$108</td></tr>
<tr><td>10%</td><td>$231</td><td>$203</td><td>$180</td></tr>
<tr><td>15%</td><td>$346</td><td>$305</td><td>$270</td></tr>
</tbody></table></div>
<p>A single filer earning $60,000 sits in the 12% federal bracket after the standard deduction, so moving from 3% to 6% costs about $61 more per paycheck while putting $69 more of your own money and $35 of your employer's into the account. Social Security and Medicare tax still apply to 401(k) contributions, and most states with an income tax also exempt them, which shrinks the take-home drop a little further. Roth 401(k) contributions work differently: they come out after tax, so the paycheck drop equals the full amount, in exchange for tax-free withdrawals later. The <a href="paycheck-calculator.html">paycheck calculator</a> shows the exact effect with your state and filing status.</p>

<h2>Starting age matters as much as the rate</h2>
<p>Here is the same worker saving 10% with the same match and return, but starting at different ages. Everyone retires at 67, and everyone starts at $60,000 a year, so the only difference is time.</p>
<div class="table-scroll"><table>
<thead><tr><th>Start at</th><th>Your deposits</th><th>Employer match</th><th>Balance at 67</th><th>In today's dollars</th></tr></thead>
<tbody>
<tr><td>25</td><td>$492,139</td><td>$147,642</td><td>$2,168,199</td><td>$768,594</td></tr>
<tr><td>30</td><td>$397,045</td><td>$119,114</td><td>$1,513,300</td><td>$606,935</td></tr>
<tr><td>35</td><td>$315,017</td><td>$94,505</td><td>$1,038,610</td><td>$471,291</td></tr>
<tr><td>40</td><td>$244,258</td><td>$73,277</td><td>$696,563</td><td>$357,615</td></tr>
<tr><td>45</td><td>$183,221</td><td>$54,966</td><td>$451,895</td><td>$262,490</td></tr>
<tr><td>50</td><td>$130,570</td><td>$39,171</td><td>$278,492</td><td>$183,024</td></tr>
</tbody></table></div>
<p>Each five years of delay costs roughly a third of the final balance. The 25-year-old and the 35-year-old deposit about $177,000 apart, yet end up about $1.13 million apart, because the earliest dollars have the most years to compound. If you are starting late, a higher rate is the main lever you have. The IRS lets workers 50 and older add catch-up contributions on top of the regular limit for exactly this reason.</p>

<h2>If returns come in lower</h2>
<p>A 6% average is an assumption, and real returns arrive unevenly. This table shows how much the balance at 67 depends on that one input, for the same 30-year-old.</p>
<div class="table-scroll"><table>
<thead><tr><th>Average return</th><th>6% contribution</th><th>10% contribution</th><th>15% contribution</th></tr></thead>
<tbody>
<tr><td>4%</td><td>$706,601</td><td>$1,020,646</td><td>$1,413,202</td></tr>
<tr><td>5%</td><td>$856,868</td><td>$1,237,698</td><td>$1,713,736</td></tr>
<tr><td>6%</td><td>$1,047,670</td><td>$1,513,300</td><td>$2,095,339</td></tr>
<tr><td>7%</td><td>$1,290,834</td><td>$1,864,538</td><td>$2,581,668</td></tr>
</tbody></table></div>
<p>One useful way to read it: saving 10% at a 4% return ends up close to saving 6% at 6%. A higher savings rate is something you control, and it protects you against a weak market in a way that hoping for higher returns cannot. Fund fees come straight out of the return, so a plan with expensive funds pushes you toward the lower rows.</p>

<h2>Raising your rate a little at a time</h2>
<p>If 10% feels out of reach today, you do not have to get there at once. Many plans offer automatic increases, and under SECURE 2.0 most new 401(k) plans set up after 2022 must enroll workers automatically and raise their rate by one point a year until it reaches at least 10%.</p>
<p>We modeled that path for our worker: start at 3%, add one point each year, and stop at 10% in year eight. The balance at 67 comes to about $1,365,000, compared with $524,000 for staying at 3% and $1,513,000 for starting at 10% right away. Because each step lines up with a 3% raise, take-home pay keeps growing in most years even as the savings rate climbs. Timing the increase with your raise is an easy way to save more without feeling a pay cut.</p>

<h2>So how much should you contribute?</h2>
<p>Start with enough to get the full employer match, because nothing else in your finances pays back as fast. From there, a target in the range of 10% to 15% of pay, counting the match, is a common rule of thumb for someone starting around 30. Starting later, or hoping to retire earlier, points to the higher end or above. If you also carry high-interest credit card debt, paying that down beside the match can be the better use of extra money, since a card charging over 20% costs more than most investments earn.</p>
<p>The IRS caps your own 401(k) contributions at $24,500 for 2026, with an extra $8,000 for workers 50 and older and $11,250 for ages 60 to 63. Most people never get close, so the limit is rarely the thing holding a savings rate down.</p>
<p>Run your own salary, match and balance in the <a href="401k-calculator.html">401(k) calculator</a>, which applies the current limits and shows how much of the result comes from you, your employer and growth. To see how money saved outside the plan could grow, try the <a href="compound-interest-calculator.html">compound interest calculator</a>.</p>

<h2>Frequently asked questions</h2>
<div class="faq">
{faq}
</div>
<p class="note">Last reviewed: November 2026. Projections are estimates based on the stated assumptions, not a guarantee of future returns or financial advice.</p>
</article>""",
        "faq": [
            ("What percent should I put in my 401(k)?",
             "At least enough to get your full employer match, then aim for 10% to 15% of pay including the match if you can. In our example, a 30-year-old earning $60,000 who saves 10% with a 50% match up to 6% could reach about $1.5 million at 67 at a 6% return, or about $607,000 in today's dollars."),
            ("Is 6% enough for a 401(k)?",
             "It is often enough to get the full match, which is the most valuable step. On its own it may fall short for retirement. In our example, 6% grows to about $420,000 in today's dollars by 67, against about $607,000 at 10%."),
            ("How much does a 401(k) contribution reduce my paycheck?",
             "Less than the amount you save, because traditional contributions are taken before federal income tax. On $60,000 paid every two weeks, a 6% contribution puts $138 into the account and lowers take-home pay by about $122 in the 12% bracket."),
            ("Is it too late to start a 401(k) at 45?",
             "No, but you will need a higher rate. Saving 10% from 45 to 67 in our example grows to about $452,000, a third of what starting at 30 produces. Catch-up contributions after 50 let you put in more than the regular limit."),
            ("What is the 401(k) contribution limit for 2026?",
             "The IRS limit for employee contributions is $24,500. Workers 50 and older can add $8,000, and those aged 60 to 63 can add $11,250 instead. Employer matching contributions do not count toward your personal limit."),
        ],
    },
    "salary-after-taxes-2026.html": {
        "title": "How Much Is $50,000, $75,000 or $100,000 a Year After Taxes? 2026 Tables",
        "description": "Take-home pay in 2026 for salaries from $40,000 to $200,000, what state income tax does to a $75,000 paycheck, and how much a raise or a 401(k) changes it.",
        "related": "paycheck-calculator.html",
        "published": "2026-12-01",
        "body": """<article class="prose">
<h1>How much is my salary after taxes in 2026?</h1>
<p class="lede">A job offer is quoted before taxes. Your bank account sees what is left after federal income tax, Social Security, Medicare and, in most states, state income tax. Here is how big that gap is at common salaries.</p>

<p>The gap is larger than many people expect, and it is not a fixed share. It grows with income, it changes a lot from state to state, and it depends on what you put into a 401(k). We ran a range of salaries through the same 2026 tax tables our <a href="paycheck-calculator.html">paycheck calculator</a> uses, so you can see the take-home figure without entering anything first.</p>

<h2>The assumptions</h2>
<p>Unless a section says otherwise, every example is a single filer who takes the standard deduction, has no other income, makes no pre-tax contributions and lives in a state without an income tax on wages, such as Texas or Florida. That isolates the federal part, which everyone pays. The 2026 standard deduction is $16,100 for a single filer and $32,200 for a married couple filing jointly, according to the IRS. Social Security takes 6.2% of wages up to $184,500 in 2026, the limit set by the Social Security Administration, and Medicare takes 1.45% of all wages.</p>
<p>The results are yearly tax, not paycheck withholding. Your employer withholds based on your W-4, so the amount taken from each check can be a little higher or lower, and the difference comes back as a refund or a balance due in April. Tax credits, such as the child tax credit, are left out; they would raise take-home pay for people who qualify.</p>

<h2>Take-home pay by salary, single filer, no state income tax</h2>
<div class="table-scroll"><table>
<thead><tr><th>Salary</th><th>Federal taxes</th><th>Take-home</th><th>Monthly</th></tr></thead>
<tbody>
<tr><td>$40,000</td><td>$5,680</td><td>$34,320</td><td>$2,860</td></tr>
<tr><td>$50,000</td><td>$7,645</td><td>$42,355</td><td>$3,530</td></tr>
<tr><td>$60,000</td><td>$9,610</td><td>$50,390</td><td>$4,199</td></tr>
<tr><td>$75,000</td><td>$13,408</td><td>$61,592</td><td>$5,133</td></tr>
<tr><td>$100,000</td><td>$20,820</td><td>$79,180</td><td>$6,598</td></tr>
<tr><td>$125,000</td><td>$28,296</td><td>$96,704</td><td>$8,059</td></tr>
<tr><td>$150,000</td><td>$36,209</td><td>$113,791</td><td>$9,483</td></tr>
<tr><td>$200,000</td><td>$51,073</td><td>$148,927</td><td>$12,411</td></tr>
</tbody></table></div>
<p>At $50,000 you keep about 85% of your pay. At $100,000 you keep about 79%, and at $200,000 about 74.5%. Those shares are your effective tax rate turned around: 15.3%, 20.8% and 25.5% of gross pay going to federal taxes.</p>
<p>Federal taxes here means income tax plus Social Security and Medicare, and at lower salaries the second part is as big as the first or bigger. At $40,000, income tax is $2,620 while Social Security and Medicare take $3,060. At $50,000 the two are nearly equal, $3,820 and $3,825. Those two taxes have no standard deduction, so they apply from the first dollar, which is why the effective rate never falls much below 7.65% even for low earners. At the other end, the Social Security part stops growing once wages pass $184,500, so at $200,000 those two taxes come to $14,339, about 7.2% of pay rather than 7.65%.</p>

<h2>Why a bigger salary does not mean a lower paycheck</h2>
<p>A common worry is that a raise will push you into a higher bracket and leave you with less. That cannot happen with federal income tax. The higher rate only applies to the dollars above the bracket line, not to your whole salary. A single filer earning $75,000 in 2026 has $58,900 of taxable income after the standard deduction. The first $12,400 is taxed at 10%, the next $38,000 at 12%, and only the last $8,500 at 22%. That adds up to $7,670, or about 10% of the salary, even though the top bracket reached is 22%.</p>
<p>The rate that matters for a raise is that top, or marginal, rate plus 7.65% for Social Security and Medicare. Here is how much of a $5,000 raise you would actually keep.</p>
<div class="table-scroll"><table>
<thead><tr><th>Salary before the raise</th><th>Kept in Texas</th><th>Kept in California</th></tr></thead>
<tbody>
<tr><td>$45,000</td><td>$4,018 (80%)</td><td>$3,757 (75%)</td></tr>
<tr><td>$70,000</td><td>$3,518 (70%)</td><td>$3,118 (62%)</td></tr>
<tr><td>$100,000</td><td>$3,518 (70%)</td><td>$3,052 (61%)</td></tr>
<tr><td>$130,000</td><td>$3,418 (68%)</td><td>$2,952 (59%)</td></tr>
</tbody></table></div>
<p>Even in the worst row you keep well over half of the raise. When you weigh a raise against extra hours, a longer commute or a move, use these kept amounts rather than the headline number.</p>

<h2>What your state takes from a $75,000 salary</h2>
<p>Nine states, including Texas, Florida, Washington and Tennessee, do not tax wages. Everywhere else, the state takes another slice, and the size of that slice varies far more than most people assume. The table uses the 2026 state brackets, deductions and exemptions built into our paycheck calculator, for a single filer with no pre-tax deductions. City and county income taxes, which apply in places like New York City and many towns in Pennsylvania, Ohio and Michigan, are not included.</p>
<div class="table-scroll"><table>
<thead><tr><th>State</th><th>State income tax</th><th>Take-home per year</th><th>Per month</th></tr></thead>
<tbody>
<tr><td>Texas, Florida (none)</td><td>$0</td><td>$61,592</td><td>$5,133</td></tr>
<tr><td>Ohio</td><td>$1,280</td><td>$60,312</td><td>$5,026</td></tr>
<tr><td>Arizona</td><td>$1,666</td><td>$59,926</td><td>$4,994</td></tr>
<tr><td>Pennsylvania</td><td>$2,302</td><td>$59,290</td><td>$4,941</td></tr>
<tr><td>North Carolina</td><td>$2,484</td><td>$59,109</td><td>$4,926</td></tr>
<tr><td>California</td><td>$2,788</td><td>$58,805</td><td>$4,900</td></tr>
<tr><td>Georgia</td><td>$3,270</td><td>$58,323</td><td>$4,860</td></tr>
<tr><td>New York</td><td>$3,453</td><td>$58,140</td><td>$4,845</td></tr>
<tr><td>Illinois</td><td>$3,568</td><td>$58,025</td><td>$4,835</td></tr>
<tr><td>Oregon</td><td>$5,733</td><td>$55,860</td><td>$4,655</td></tr>
</tbody></table></div>
<p>California surprises people. Its top rates are the highest in the country, but they start at very high incomes, so at $75,000 a single filer there pays less state tax than one in Georgia or Illinois. Oregon goes the other way: its rates climb quickly, and at this salary it takes about $478 a month, more than twice what California takes.</p>
<p>The ranking shifts as income rises. At $120,000 the California figure grows to $6,930 a year, ahead of New York at $6,040 and Illinois at $5,795, while Oregon reaches $9,670. If you are comparing job offers in two states, run both salaries through the <a href="paycheck-calculator.html">paycheck calculator</a> with the right state selected instead of relying on a state's reputation.</p>

<h2>How a 401(k) changes take-home pay</h2>
<p>Traditional 401(k) contributions come out before federal income tax, so each dollar you save shrinks your paycheck by less than a dollar. They do not reduce Social Security and Medicare tax. Here is a $75,000 salary in Texas, paid every two weeks, at different contribution rates. The 2026 limit on employee contributions is $24,500, per the IRS, which none of these rows reach.</p>
<div class="table-scroll"><table>
<thead><tr><th>Rate</th><th>Saved</th><th>Take-home</th><th>Tax avoided</th></tr></thead>
<tbody>
<tr><td>0%</td><td>$0</td><td>$61,592</td><td>$0</td></tr>
<tr><td>3%</td><td>$2,250</td><td>$59,838</td><td>$495</td></tr>
<tr><td>6%</td><td>$4,500</td><td>$58,082</td><td>$990</td></tr>
<tr><td>10%</td><td>$7,500</td><td>$55,742</td><td>$1,650</td></tr>
<tr><td>15%</td><td>$11,250</td><td>$52,542</td><td>$2,200</td></tr>
</tbody></table></div>
<p>Saving 6% puts $4,500 a year into the account but lowers each biweekly paycheck by only $135. Up to 10%, every contributed dollar saves 22 cents of federal tax, because it comes off the top of the 22% bracket. At 15% the contributions dip into the 12% bracket, so the saving per extra dollar drops. In a state with an income tax the saving is usually bigger: in California the same 6% lowers take-home pay by $3,150 instead of $3,510. Pennsylvania and New Jersey are exceptions, because they still tax 401(k) contributions at the state level.</p>
<p>The tax is postponed, not erased. You pay income tax when you withdraw the money in retirement. A Roth 401(k) works the other way, with no deduction now and tax-free withdrawals later. Our <a href="401k-calculator.html">401(k) calculator</a> shows what each contribution rate could grow to.</p>

<h2>Married couples</h2>
<p>Filing jointly doubles the standard deduction and the width of the lower brackets. A single earner supporting a household gets the biggest benefit. On a $100,000 salary in a state without income tax, a married couple filing jointly keeps $84,710 a year, against $79,180 for a single filer, a difference of about $460 a month. At $150,000 the joint return keeps $123,185, compared with $113,791 for a single filer. When both spouses work, the benefit is smaller, and the W-4 needs care so that withholding from two jobs does not fall short.</p>

<h2>Turning hourly pay into take-home pay</h2>
<p>If you are paid by the hour, multiply your rate by 2,080, the hours in a full-time year, to get a salary, then use the tables above. A $25 hourly job works out to $52,000 a year and about $43,962 after federal taxes for a single filer with no state income tax, or roughly $21 for every hour worked. A $40 rate becomes $83,200 and about $67,361 after tax. The <a href="salary-to-hourly-calculator.html">salary to hourly calculator</a> handles the conversion for other schedules, including unpaid weeks off.</p>

<h2>Getting your own number</h2>
<p>The tables give a quick sense of scale, but your paycheck also depends on health insurance premiums, 401(k) contributions, your filing status and your state. The <a href="paycheck-calculator.html">paycheck calculator</a> takes all of these, shows the amount per paycheck for weekly, biweekly, semimonthly or monthly pay, and splits it into federal, state, Social Security and Medicare. If your actual check is far from the estimate, the IRS Tax Withholding Estimator can tell you whether to change your W-4.</p>

<h2>Frequently asked questions</h2>
<div class="faq">
{faq}
</div>
<p class="note">Last reviewed: December 2026. Figures are estimates for planning based on 2026 tax rules, not tax advice.</p>
</article>""",
        "faq": [
            ("How much is $75,000 a year after taxes?",
             "For a single filer in a state with no income tax, about $61,592 a year in 2026, which is $5,133 a month or $2,369 every two weeks. In the states we compared, state income tax lowers that by about $1,300 to $5,700 a year."),
            ("How much is $100,000 a year after taxes?",
             "About $79,180 a year for a single filer with no state income tax, or $6,598 a month. Federal income tax is $13,170 and Social Security and Medicare are $7,650. A married couple filing jointly on one $100,000 salary keeps about $84,710."),
            ("What percentage of my paycheck goes to taxes?",
             "For a single filer with no state income tax, federal income tax plus Social Security and Medicare take about 15% of a $50,000 salary, 21% of $100,000 and about a quarter of $200,000. State income tax adds anywhere from nothing to several more percentage points."),
            ("Will a raise put me in a higher tax bracket and lower my take-home pay?",
             "No. A higher federal bracket only applies to the income above the bracket line. A single filer earning $70,000 who gets a $5,000 raise keeps about $3,518 of it in Texas and about $3,118 in California."),
            ("Why is my paycheck different from these numbers?",
             "Paychecks are based on withholding from your W-4, and they also reflect health insurance, retirement contributions, local taxes and other deductions. The tables show yearly tax for a simple case. Enter your own details in the paycheck calculator for a closer estimate."),
        ],
    },
    "how-much-will-500-a-month-grow.html": {
        "title": "How Much Will $500 a Month Grow? Compound Interest by Year",
        "description": "What $500 a month becomes after 10, 20, 30 and 40 years at 4%, 6% and 8%, what waiting ten years costs, and how inflation and fees change the result.",
        "related": "compound-interest-calculator.html",
        "published": "2026-12-04",
        "body": """<article class="prose">
<h1>How much will $500 a month grow?</h1>
<p class="lede">Saved in a drawer, $500 a month for 30 years is $180,000. Invested at a steady 6%, it is about $502,000. Most of the difference is interest earned on earlier interest, and almost all of it arrives late.</p>

<p>Compound interest is easy to describe and hard to feel, because the early years look disappointing. This guide puts numbers on it. Every figure below comes from the same formula our <a href="compound-interest-calculator.html">compound interest calculator</a> uses, so you can rerun any of them with your own amounts.</p>

<h2>The assumptions</h2>
<p>Unless a section says otherwise, each example starts from zero and adds $500 at the end of every month, with interest compounded monthly. The rate is a fixed annual return that never changes from year to year. There are no taxes, no fees and no withdrawals.</p>
<p>Real investments do not behave like that. A savings account rate moves with the market, and stocks rise and fall from one year to the next, sometimes sharply. A fixed rate is still the honest way to compare scenarios, as long as you read the results as "what this rate would produce" and not as a promise. We use 4%, 6%, 7% and 8% as round numbers, not as forecasts for any particular account or fund.</p>

<h2>$500 a month at three rates</h2>
<div class="table-scroll"><table>
<thead><tr><th>Years</th><th>At 4%</th><th>At 6%</th><th>At 8%</th></tr></thead>
<tbody>
<tr><td>10</td><td>$73,625</td><td>$81,940</td><td>$91,473</td></tr>
<tr><td>20</td><td>$183,387</td><td>$231,020</td><td>$294,510</td></tr>
<tr><td>30</td><td>$347,025</td><td>$502,258</td><td>$745,180</td></tr>
<tr><td>40</td><td>$590,981</td><td>$995,745</td><td>$1,745,504</td></tr>
</tbody></table></div>
<p>Two things stand out. First, time does more than the rate in the early years. After 10 years the gap between 4% and 8% is under $18,000. After 40 years it is more than $1.1 million.</p>
<p>Second, the balance does not grow in a straight line. At 6%, the first 20 years produce about $231,000. The next 20 add about $765,000, even though you deposit exactly the same $120,000 in each half. The later years are where compounding does its real work, which is why stopping early, or starting late, costs so much.</p>

<h2>When interest starts doing the heavy lifting</h2>
<p>Here is the same $500 a month at 7%, looked at year by year. Your deposits are simply $6,000 a year, so after 10 years you have put in $60,000 and after 30 years $180,000. The last column is the interest earned in that single year.</p>
<div class="table-scroll"><table>
<thead><tr><th>Year</th><th>Balance</th><th>Interest so far</th><th>Interest that year</th></tr></thead>
<tbody>
<tr><td>5</td><td>$35,796</td><td>$5,796</td><td>$2,192</td></tr>
<tr><td>10</td><td>$86,542</td><td>$26,542</td><td>$5,613</td></tr>
<tr><td>15</td><td>$158,481</td><td>$68,481</td><td>$10,463</td></tr>
<tr><td>20</td><td>$260,463</td><td>$140,463</td><td>$17,338</td></tr>
<tr><td>25</td><td>$405,036</td><td>$255,036</td><td>$27,085</td></tr>
<tr><td>30</td><td>$609,985</td><td>$429,985</td><td>$40,902</td></tr>
</tbody></table></div>
<p>In year 11 the account earns more in interest than the $6,000 you add that year. From then on the money is working harder than you are. By year 19 the total interest is larger than everything you have deposited, and by year 30 interest makes up about 70% of the balance.</p>
<p>The first five years are the discouraging part. After $30,000 of deposits you have earned less than $6,000. This is the stretch where many people decide that saving "does not really work" and stop, just before it starts to.</p>

<h2>What waiting costs</h2>
<p>The same $500 a month at 7%, stopped at age 65, gives very different results depending on when you begin.</p>
<div class="table-scroll"><table>
<thead><tr><th>Start at age</th><th>Balance at 65</th><th>You put in</th><th>Interest earned</th></tr></thead>
<tbody>
<tr><td>25</td><td>$1,312,407</td><td>$240,000</td><td>$1,072,407</td></tr>
<tr><td>30</td><td>$900,527</td><td>$210,000</td><td>$690,527</td></tr>
<tr><td>35</td><td>$609,985</td><td>$180,000</td><td>$429,985</td></tr>
<tr><td>45</td><td>$260,463</td><td>$120,000</td><td>$140,463</td></tr>
<tr><td>55</td><td>$86,542</td><td>$60,000</td><td>$26,542</td></tr>
</tbody></table></div>
<p>Starting at 35 instead of 25 means $60,000 less in deposits but about $700,000 less at 65. To end up with the same $1.31 million, the person who starts at 35 would need to save about $1,076 a month, more than twice as much. Starting at 45, it would take about $2,519 a month.</p>
<p>The lesson is not that it is too late at 45. Saving $500 a month from 45 still more than doubles your deposits. The lesson is that a small amount started now usually beats a larger amount started "when things settle down."</p>

<h2>Inflation: what that balance will actually buy</h2>
<p>A dollar in 30 years will buy less than a dollar today, so a big future number can be misleading. The Federal Reserve aims for inflation of 2% a year over the longer run, though actual inflation has been well above that at times.</p>
<p>At 7%, $500 a month grows to $609,985 after 30 years. In today's dollars that is about $336,800 if inflation averages 2%, and about $251,300 if it averages 3%. The deposits themselves lose value too, which is one reason to raise your monthly amount as your income grows rather than keeping it fixed for decades.</p>
<p>A simple shortcut is to run the calculator with the rate minus expected inflation. Using 4% instead of 7% gives $347,025 after 30 years, which is close to the 3% inflation figure above and is already stated in today's money.</p>

<h2>Fees compound too</h2>
<p>A fee taken as a percentage of your balance works exactly like negative interest. If an investment earns 7% but charges 1% a year, you are effectively earning 6%. On $500 a month for 30 years, that is $502,258 instead of $609,985, a difference of about $107,700. That one percentage point costs more than half of everything you deposited.</p>
<p>The same math applies to fund expense ratios, advisory fees and the fees inside some retirement plans. Look for them on the fund's fact sheet or your plan's fee disclosure, and compare them with lower cost options covering the same kind of investment.</p>

<h2>Does the compounding schedule matter?</h2>
<p>Banks advertise daily or monthly compounding as if it were a big deal. It is not. Here is $10,000 left alone for 10 years at a 5% stated rate.</p>
<div class="table-scroll"><table>
<thead><tr><th>Compounding</th><th>Balance after 10 years</th></tr></thead>
<tbody>
<tr><td>Annually</td><td>$16,289</td></tr>
<tr><td>Quarterly</td><td>$16,436</td></tr>
<tr><td>Monthly</td><td>$16,470</td></tr>
<tr><td>Daily</td><td>$16,487</td></tr>
</tbody></table></div>
<p>Daily beats monthly by $17 over a decade. The rate and the time matter far more. When comparing savings accounts, look at the APY, the annual percentage yield, which already includes the effect of compounding, so two accounts can be compared directly. A 4% rate compounded daily, for example, is an APY of about 4.08%.</p>

<h2>A quick check: the rule of 72</h2>
<p>Divide 72 by the annual rate to estimate how many years it takes a single lump sum to double. At 7% that gives about 10.3 years, and the exact figure with monthly compounding is 9.9 years. So $10,000 left at 7% becomes about $20,100 after 10 years, $40,400 after 20 and $81,200 after 30. The rule is handy for spotting claims that are too good to be true: anything promising to double your money in two or three years implies a rate that no ordinary investment delivers safely.</p>

<h2>Putting it to work</h2>
<p>Where the $500 goes matters as much as the amount. Money you need within a few years belongs somewhere stable, such as an insured savings account, even though the rate is lower. Money for retirement decades away is usually invested through a 401(k) or an IRA, where the tax treatment lets more of the return stay in the account and compound.</p>
<p>Try your own amount and rate in the <a href="compound-interest-calculator.html">compound interest calculator</a>, which shows the balance year by year. If you have a target in mind, the <a href="savings-goal-calculator.html">savings goal calculator</a> works backward to the monthly amount you need, and the <a href="401k-calculator.html">401(k) calculator</a> adds an employer match to the picture.</p>

<h2>Frequently asked questions</h2>
<div class="faq">
{faq}
</div>
<p class="note">Last reviewed: December 2026. Figures are estimates for planning, not investment advice. Returns are not guaranteed and investments can lose value.</p>
</article>""",
        "faq": [
            ("How much will $500 a month be worth in 30 years?",
             "You deposit $180,000. At a steady 4% it grows to about $347,000, at 6% to about $502,000 and at 8% to about $745,000, assuming monthly compounding and no taxes or fees. Real returns vary from year to year."),
            ("How long does it take to save $1 million with $500 a month?",
             "At a steady 7% it takes about 36 and a half years. At 6% it takes about 40 years, and at 8% about 33 and a half. Raising the monthly amount over time shortens this a lot."),
            ("Is it better to start saving early or to save more later?",
             "Starting early usually wins. At 7%, $500 a month from 25 to 65 grows to about $1.31 million. Starting at 35, you would need about $1,076 a month to reach the same amount."),
            ("Does daily compounding make a big difference?",
             "Very little. On $10,000 at 5% for 10 years, daily compounding beats monthly by about $17. Compare accounts by APY, which already includes compounding."),
            ("Should I account for inflation?",
             "Yes, for long goals. A simple way is to subtract expected inflation from your rate. At 7% with 3% inflation, $500 a month for 30 years is worth about $251,000 in today's dollars, not $610,000."),
        ],
    },
    "how-much-does-a-10000-personal-loan-cost.html": {
        "title": "How Much Does a $10,000 Personal Loan Cost? Payments by Rate and Term",
        "description": "Monthly payments and total interest on a $10,000 personal loan at 8% to 30%, how origination fees raise the APR, and what early payoff really saves.",
        "related": "personal-loan-calculator.html",
        "published": "2026-12-08",
        "body": """<article class="prose">
<h1>How much does a $10,000 personal loan cost?</h1>
<p class="lede">At 12% over three years, a $10,000 personal loan costs about $1,960 in interest. At 24% over five years, it costs about $7,260. Same amount borrowed, nearly four times the price.</p>

<p>Personal loan offers are easy to get and hard to compare. One lender quotes a low rate with a fee, another a higher rate without one, and a third pushes a long term with a small payment. This guide works through the numbers for a $10,000 loan so you can see which of those choices actually moves the cost. Every figure comes from the same formulas our <a href="personal-loan-calculator.html">personal loan calculator</a> uses, so you can rerun any of them with your own offer.</p>

<h2>The assumptions</h2>
<p>Each example is a standard fixed-rate installment loan with equal monthly payments, which is how most personal loans in the US are set up. Interest is charged monthly on the remaining balance. Unless a section says otherwise, there is no origination fee, no late fee and no prepayment penalty, and you make every payment on time.</p>
<p>The rates of 8% to 30% are round numbers that span what borrowers with very different credit can see. They are not a quote and not a market average. Your own rate depends mostly on your credit score, your income and your existing debts, and the only way to know it is to check offers from lenders.</p>

<h2>Monthly payment by rate and term</h2>
<p>Here is what $10,000 costs each month at five rates and three common terms.</p>
<div class="table-scroll"><table>
<thead><tr><th>Rate</th><th>24 months</th><th>36 months</th><th>60 months</th></tr></thead>
<tbody>
<tr><td>8%</td><td>$452.27</td><td>$313.36</td><td>$202.76</td></tr>
<tr><td>12%</td><td>$470.73</td><td>$332.14</td><td>$222.44</td></tr>
<tr><td>18%</td><td>$499.24</td><td>$361.52</td><td>$253.93</td></tr>
<tr><td>24%</td><td>$528.71</td><td>$392.33</td><td>$287.68</td></tr>
<tr><td>30%</td><td>$559.13</td><td>$424.52</td><td>$323.53</td></tr>
</tbody></table></div>
<p>Notice how little the rate changes the payment on a short loan. Over 24 months, going from 8% to 30% adds about $107 a month. The term changes it far more: at 12%, stretching from 24 to 60 months cuts the payment by almost $250. That is why lenders like to talk about the monthly figure. It hides the part that costs you the most.</p>

<h2>Total interest by rate and term</h2>
<p>The same loans, looked at by the interest you pay over the whole life of the loan.</p>
<div class="table-scroll"><table>
<thead><tr><th>Rate</th><th>24 months</th><th>36 months</th><th>60 months</th></tr></thead>
<tbody>
<tr><td>8%</td><td>$855</td><td>$1,281</td><td>$2,166</td></tr>
<tr><td>12%</td><td>$1,298</td><td>$1,957</td><td>$3,347</td></tr>
<tr><td>18%</td><td>$1,982</td><td>$3,015</td><td>$5,236</td></tr>
<tr><td>24%</td><td>$2,689</td><td>$4,124</td><td>$7,261</td></tr>
<tr><td>30%</td><td>$3,419</td><td>$5,283</td><td>$9,412</td></tr>
</tbody></table></div>
<p>Now the picture flips. At 30% over five years, you pay almost as much in interest as you borrowed. At 12%, choosing 60 months over 36 lowers the payment by about $110 but adds about $1,390 of interest.</p>
<p>A useful way to read the two tables together: pick the shortest term whose payment fits comfortably in your budget, not the longest term the lender offers. If the 36-month payment is a stretch but the 48-month one is fine, 48 months is a reasonable middle. At 12%, that is $263.34 a month and about $2,640 of interest.</p>

<h2>How an origination fee changes the real rate</h2>
<p>Many online lenders charge an origination fee, a one-time charge that is usually subtracted from the money you receive. You still repay the full $10,000 plus interest, but you only get, say, $9,500 in your account. That is why the Truth in Lending Act requires lenders to show the annual percentage rate (APR), which folds the fee into a single yearly cost.</p>
<p>What surprised us when we ran the numbers is how much the term matters here. The fee is paid once, so a short loan spreads it over fewer months and the APR jumps. These are all $10,000 loans at a 12% interest rate.</p>
<div class="table-scroll"><table>
<thead><tr><th>Fee</th><th>12 months</th><th>36 months</th><th>60 months</th></tr></thead>
<tbody>
<tr><td>None</td><td>12.00%</td><td>12.00%</td><td>12.00%</td></tr>
<tr><td>3%</td><td>17.82%</td><td>14.13%</td><td>13.35%</td></tr>
<tr><td>5%</td><td>21.86%</td><td>15.61%</td><td>14.28%</td></tr>
<tr><td>8%</td><td>28.14%</td><td>17.90%</td><td>15.74%</td></tr>
</tbody></table></div>
<p>An 8% fee on a one-year loan turns a 12% rate into an APR above 28%. On a five-year loan the same fee adds less than four points. So if you plan to borrow briefly, a no-fee loan at a somewhat higher rate is often the cheaper choice. Compare offers by APR for the term you will actually choose, not by the advertised interest rate.</p>
<p>In dollars, the fee is easy to see. At 12% over 36 months, total interest is $1,957 with no fee. Add a 3% fee and the full cost of borrowing is $2,257, a 5% fee makes it $2,457, and an 8% fee makes it $2,757.</p>

<h2>If you need the full $10,000 in hand</h2>
<p>When the fee comes out of the loan, you have to borrow a little more to end up with the amount you need. Divide the cash you need by one minus the fee rate. These figures assume 12% over 36 months.</p>
<div class="table-scroll"><table>
<thead><tr><th>Fee</th><th>Borrow</th><th>Payment</th><th>Total cost</th></tr></thead>
<tbody>
<tr><td>3%</td><td>$10,309</td><td>$342.42</td><td>$2,327</td></tr>
<tr><td>5%</td><td>$10,526</td><td>$349.62</td><td>$2,586</td></tr>
<tr><td>8%</td><td>$10,870</td><td>$361.03</td><td>$2,997</td></tr>
</tbody></table></div>
<p>Total cost here means the fee plus all the interest. Borrowing extra to cover the fee means you also pay interest on the fee, which is why these totals are a bit higher than the ones in the previous section.</p>

<h2>What paying early actually saves</h2>
<p>Because interest is charged on the remaining balance, extra payments cut the cost of a personal loan directly. Take $10,000 at 15% over 60 months. The payment is $237.90 and, paid on schedule, total interest is about $4,274.</p>
<p>Add $100 to every payment and the loan is gone in 38 months instead of 60, with about $2,565 of interest. That saves roughly $1,709. Paying the loan off in one go after 24 months works too: by then you have paid about $2,572 of interest, the balance is about $6,863, and clearing it skips the remaining $1,702 of interest.</p>
<p>The one thing early payoff does not give back is an origination fee. If that same loan had a 5% fee, its APR over the full five years would be 17.35%. Pay it off after 24 months and the effective rate on what you borrowed rises to about 18.5%, and after 12 months to about 21%. Paying early still saves money in dollars, but the fee weighs more on a short loan, the same pattern as in the fee table. If you already expect to repay quickly, that is one more reason to look for a loan with no fee.</p>
<p>Most personal lenders do not charge a prepayment penalty, but check the loan agreement before you sign. The Truth in Lending disclosure you receive should say whether one applies.</p>

<h2>Getting a lower rate before you sign</h2>
<p>The rate is set mainly by your credit, so the cheapest move is often small and early. Check your credit reports for errors, which you can get free from each of the three nationwide bureaus through AnnualCreditReport.com. Paying down card balances before you apply can lower your credit utilization and, with it, the rate you are offered.</p>
<p>Lenders also look at your debt-to-income ratio, the share of your gross monthly income that goes to debt payments. Run yours through the <a href="debt-to-income-calculator.html">debt-to-income calculator</a> with the new payment included, because a loan that pushes the ratio too high can be declined or priced higher.</p>
<p>Finally, compare more than one offer. Many lenders let you see an estimated rate with a soft credit check, which does not affect your score. Credit unions are worth including, as they often have lower rates and smaller fees than online lenders.</p>

<h2>Is a personal loan the right tool?</h2>
<p>A personal loan makes the most sense when it replaces more expensive debt or pays for something you need with a clear end date. Moving a credit card balance to a lower-rate installment loan can save a lot of interest, and the <a href="credit-card-payoff-calculator.html">credit card payoff calculator</a> shows what the cards would cost if you kept paying them as they are. It makes less sense for spending you could save up for over a few months, since even a good rate adds hundreds of dollars to the price.</p>
<p>To test your own offer, enter the amount, rate, term and fee in the <a href="personal-loan-calculator.html">personal loan calculator</a>. It shows the payment, the total interest, the cash you actually receive and the true APR side by side.</p>

<h2>Frequently asked questions</h2>
<div class="faq">
{faq}
</div>
<p class="note">Last reviewed: December 2026. Figures are estimates for planning and assume a fixed rate with on-time payments. Your actual rate, fees and terms come from the lender's disclosure.</p>
</article>""",
        "faq": [
            ("What is the monthly payment on a $10,000 personal loan?",
             "It depends on the rate and term. At 12%, it is about $471 over 24 months, $332 over 36 months and $222 over 60 months. At 24%, the same terms cost about $529, $392 and $288 a month."),
            ("How much interest will I pay on a $10,000 loan?",
             "At 12% over 36 months, about $1,960. At 12% over 60 months, about $3,350. At 24% over 60 months, about $7,260, assuming no fees and on-time payments."),
            ("Is a 5% origination fee worth it?",
             "Only if the rate is low enough to make up for it. At 12% over 36 months, a 5% fee raises the APR to about 15.6%. A no-fee loan at 15% or less would be cheaper over that term."),
            ("Is it better to take a longer term for a lower payment?",
             "A longer term lowers the payment but raises total interest. At 12%, 60 months instead of 36 saves about $110 a month and costs about $1,390 more in interest. Choose the shortest term you can comfortably afford."),
            ("Do I get the origination fee back if I pay off early?",
             "Usually not. The fee is charged up front and is not refunded, so paying off early saves interest but makes the fee a larger share of what the loan cost you."),
        ],
    },
    "how-much-debt-can-i-have-to-buy-a-house.html": {
        "title": "How Much Debt Can I Have and Still Buy a House? DTI Limits by Income",
        "description": "Maximum monthly debt at 36%, 43% and 50% DTI for incomes from $48,000 to $120,000, how much mortgage each $100 of debt costs you, and which payoff lowers DTI fastest.",
        "related": "debt-to-income-calculator.html",
        "published": "2026-12-11",
        "body": """<article class="prose">
<h1>How much debt can I have and still buy a house?</h1>
<p class="lede">On a $75,000 salary, lenders that cap your debt-to-income ratio at 43% will accept about $2,688 a month of total debt payments, new mortgage included. At 50%, the cap rises to about $3,125. Every car or card payment you already have comes out of that same number.</p>

<p>Your debt-to-income ratio, or DTI, is the share of your gross monthly income that goes to required debt payments. It is one of the first things a mortgage lender checks, and it is the reason two people with the same salary can get very different approvals. This guide turns the common DTI limits into dollar amounts, shows what an existing payment does to the mortgage you can get, and walks through which debts are worth paying off before you apply. All figures come from the same simple formula our <a href="debt-to-income-calculator.html">debt-to-income calculator</a> uses: total monthly debt payments divided by gross monthly income.</p>

<h2>Which limit actually applies</h2>
<p>You will often read that 43% is the magic number. It comes from the federal ability-to-repay rules, which for years tied the general qualified mortgage definition to a 43% DTI. That rule was later changed to a price-based test, and in practice the limits you meet today depend on the loan program and how it is underwritten.</p>
<p>For conventional loans sold to Fannie Mae, the Selling Guide sets the maximum DTI at 36% for manually underwritten loans, up to 45% if the borrower meets credit score and reserve requirements, and 50% for loans run through Fannie Mae's automated system, Desktop Underwriter. Most conventional applications today go through automated underwriting, so 50% is the outer edge for many borrowers, though the system can still decline a file below that if other parts of it are weak.</p>
<p>Research from the Federal Reserve Bank of St. Louis supports this. Looking at more than 30 million home purchase applications from 2018 to 2024, the authors found that in 2024 denial rates stayed between roughly 8% and 10% across the 20% to 50% DTI range, with almost no jump at 43%. Above 50%, denials rose sharply, and above 60% more than 80% of applicants were turned down.</p>
<p>So a practical way to read the numbers is this: 36% or below is comfortable for almost any lender, up to 43% is normal, 43% to 50% can work with good credit and savings, and above 50% most applications fail.</p>

<h2>Maximum monthly debt by income</h2>
<p>Here is the total monthly debt payment each limit allows at five salaries. These are gross figures, before taxes, because lenders use gross income. The amounts include the full new housing payment: principal, interest, property taxes, homeowners insurance and any HOA dues or mortgage insurance.</p>
<div class="table-scroll"><table>
<thead><tr><th>Salary</th><th>36% DTI</th><th>43% DTI</th><th>50% DTI</th></tr></thead>
<tbody>
<tr><td>$48,000</td><td>$1,440</td><td>$1,720</td><td>$2,000</td></tr>
<tr><td>$60,000</td><td>$1,800</td><td>$2,150</td><td>$2,500</td></tr>
<tr><td>$75,000</td><td>$2,250</td><td>$2,688</td><td>$3,125</td></tr>
<tr><td>$90,000</td><td>$2,700</td><td>$3,225</td><td>$3,750</td></tr>
<tr><td>$120,000</td><td>$3,600</td><td>$4,300</td><td>$5,000</td></tr>
</tbody></table></div>
<p>The gap between the limits is bigger than it looks. At $75,000, moving from 36% to 50% frees up $875 a month. That is roughly the payment on a car loan and a student loan together, or a meaningful chunk of a mortgage.</p>
<p>Being allowed to borrow up to 50% does not mean you should. A family spending half of its gross pay on debt has much less left after taxes, retirement savings and everyday bills than the ratio suggests. Our <a href="home-affordability-calculator.html">home affordability calculator</a> starts from a more conservative 28% housing ratio for that reason.</p>

<h2>What your current debts leave for the house</h2>
<p>Because the limit covers all debts together, whatever you already owe each month reduces what is left for the mortgage dollar for dollar. Take the same $75,000 salary, or $6,250 a month, and four levels of existing payments.</p>
<div class="table-scroll"><table>
<thead><tr><th>Other debts</th><th>36% DTI</th><th>43% DTI</th><th>50% DTI</th></tr></thead>
<tbody>
<tr><td>$0</td><td>$2,250</td><td>$2,688</td><td>$3,125</td></tr>
<tr><td>$400</td><td>$1,850</td><td>$2,288</td><td>$2,725</td></tr>
<tr><td>$800</td><td>$1,450</td><td>$1,888</td><td>$2,325</td></tr>
<tr><td>$1,200</td><td>$1,050</td><td>$1,488</td><td>$1,925</td></tr>
</tbody></table></div>
<p>Each cell is the most you could spend on the full housing payment. With $1,200 of car, student loan and card payments, a buyer held to 36% has only $1,050 left, and after property taxes and insurance that supports only a small loan. The same buyer with no other debt has more than twice as much room.</p>

<h2>How much mortgage each $100 of debt costs you</h2>
<p>It helps to translate a monthly payment into the loan amount it crowds out. If you are at your DTI limit, every $100 of other debt is $100 less you can put toward principal and interest. This table converts that into the size of a 30-year fixed mortgage at three interest rates, assuming taxes and insurance stay the same.</p>
<div class="table-scroll"><table>
<thead><tr><th>Monthly debt</th><th>At 5.5%</th><th>At 6.5%</th><th>At 7.5%</th></tr></thead>
<tbody>
<tr><td>$100</td><td>$17,612</td><td>$15,821</td><td>$14,302</td></tr>
<tr><td>$300</td><td>$52,837</td><td>$47,463</td><td>$42,905</td></tr>
<tr><td>$500</td><td>$88,061</td><td>$79,105</td><td>$71,509</td></tr>
</tbody></table></div>
<p>A $500 car payment, which is not unusual for a newer vehicle, can cost you about $79,000 of borrowing power at 6.5%. That is the trade many buyers make without noticing: a car bought the year before a home purchase can shrink the house budget more than the car itself cost. You can check the payment side of this with the <a href="mortgage-calculator.html">mortgage calculator</a>.</p>

<h2>Paying off the right debt first</h2>
<p>If your ratio is a little too high, a lump sum of savings can bring it down, but only if it removes a payment. DTI counts monthly payments, not balances, so paying down a large loan usually does nothing until it is gone.</p>
<p>Here is an example. A buyer earns $6,250 a month and plans a $1,900 housing payment. They also have a $480 car payment, a $250 student loan payment, a personal loan with about $2,000 left and a $185 payment, and two credit cards with minimums of $60 and $150. Total payments are $3,025, a DTI of 48.4%. They have $2,000 they could use.</p>
<p>Putting the $2,000 toward the car loan principal leaves the car payment at $480, so the DTI stays at 48.4%. Paying off the personal loan removes $185 and brings the ratio to 45.4%. Paying off a $2,000 card balance with a $60 minimum gets it to 47.4%. The best use of the money for DTI purposes is the small loan with the large payment, even though the card probably charges a higher interest rate.</p>
<p>That last point matters for your wallet too. Once the mortgage is closed, the card is often the better target for extra cash, and the <a href="credit-card-payoff-calculator.html">credit card payoff calculator</a> shows how much interest each extra dollar saves. Before closing, the goal is the ratio.</p>

<h2>Debts that count in ways people do not expect</h2>
<p>Lenders follow written rules for payments that are not obvious from your statements. Under Fannie Mae's guide, if a student loan is in deferment or forbearance, the lender may count 1% of the balance as the monthly payment, or a fully amortizing payment based on the loan terms. On a $40,000 balance, the 1% method adds $400 a month to your debts even if you currently pay nothing. If you are on an income-driven plan with a documented $0 payment, the lender can use $0.</p>
<p>Credit cards are counted at the minimum payment on your credit report. If no minimum is reported, the lender may use 5% of the balance, which on a $5,000 balance is $250 a month. Paying a card to zero before the lender pulls your report removes it entirely.</p>
<p>Installment loans with ten or fewer payments left can generally be left out, unless the payment is large enough to affect your ability to pay. A car loan with nine payments to go might not count at all, which can change your approval more than any amount of extra principal on a newer loan.</p>
<p>Utilities, phone plans, insurance outside the mortgage payment, groceries and subscriptions do not count toward DTI. They still come out of your budget, which is why a ratio that passes underwriting is not the same as a payment you can live with.</p>

<h2>Frequently asked questions</h2>
<div class="faq">
{faq}
</div>
<p class="note">Last reviewed: December 2026. Figures are estimates for planning. Loan programs and lenders set their own DTI rules, and your lender's underwriting decision is what counts.</p>
</article>""",
        "faq": [
            ("What is the maximum debt-to-income ratio for a mortgage?",
             "For conventional loans sold to Fannie Mae, the maximum is 50% when the loan goes through Desktop Underwriter, and 36% to 45% when it is underwritten manually. Other programs and individual lenders set their own limits."),
            ("Is 43% DTI still the limit?",
             "Not for most loans. The 43% figure came from the original qualified mortgage rule, which has since changed. Federal Reserve Bank of St. Louis research found almost no jump in denial rates at 43% in 2024, while denials rose sharply above 50%."),
            ("How much debt can I have on a $75,000 salary?",
             "About $2,250 a month at 36% DTI, $2,688 at 43% and $3,125 at 50%. Those totals include the new mortgage payment with taxes and insurance, so existing debts reduce what is left for the house."),
            ("Does paying down my car loan lower my DTI?",
             "Usually not, because the monthly payment stays the same until the loan is paid off. Paying off a small loan completely, or bringing a card balance to zero, removes the payment and lowers the ratio right away."),
            ("Do student loans in deferment count toward DTI?",
             "Yes. Under Fannie Mae's rules, the lender may use 1% of the balance or a fully amortizing payment. On a $40,000 balance, 1% adds $400 a month even if you currently pay nothing."),
        ],
    },
    "how-to-calculate-salary-into-hourly.html": {
        "title": "How to Calculate Salary Into Hourly Rate: How to Find Hourly Rate from Salary",
        "description": "The 2,080-hour rule in plain English: divide a salary by your annual hours for the hourly rate, work it back from an hourly wage, and see what part-time hours and unpaid time off really do to the number.",
        "related": "salary-to-hourly-calculator.html",
        "published": "2026-12-12",
        "body": """<article class="prose">
<h1>How to calculate salary into hourly rate: how to find hourly rate from salary</h1>
<p class="lede">A $65,000 salary is $31.25 an hour at 40 hours a week for 52 weeks a year. That figure comes out of a single division, and once you can see where it comes from, you can turn any pay rate into any other one.</p>

<p>Two questions get asked together: how to calculate salary into hourly rate, and how to find hourly rate from salary. They are the same calculation run in opposite directions, and both come down to one thing: how many hours you actually work in a year.</p>

<h2>The formula</h2>
<p>Your hourly rate is your annual pay divided by the hours you work across the year:</p>
<p><strong>Hourly rate = annual salary ÷ (hours per week × paid weeks per year)</strong></p>
<p>For a standard full-time schedule of 40 hours a week for 52 weeks, that is 40 × 52 = 2,080 hours, so the shortcut is <strong>annual salary ÷ 2,080</strong>. Working the other way is the same division in reverse: <strong>annual salary = hourly rate × 2,080</strong>.</p>

<h2>Worked example: a $65,000 salary</h2>
<p>Take a $65,000 a year salary. At 40 hours a week for 52 weeks, you work 2,080 hours, so:</p>
<p>$65,000 ÷ 2,080 = <strong>$31.25 an hour</strong></p>
<p>Check it the other way: $31.25 × 2,080 = $65,000. The same salary spread across the other pay periods gives:</p>
<div class="table-scroll"><table>
<thead><tr><th>Pay period</th><th>Amount</th><th>How it is worked out</th></tr></thead>
<tbody>
<tr><td>Hourly</td><td>$31.25</td><td>$65,000 ÷ 2,080 hours</td></tr>
<tr><td>Daily</td><td>$250.00</td><td>$65,000 ÷ 260 days (5 days × 52 weeks)</td></tr>
<tr><td>Weekly</td><td>$1,250.00</td><td>$65,000 ÷ 52 weeks</td></tr>
<tr><td>Every two weeks</td><td>$2,500.00</td><td>$65,000 ÷ 26 paychecks</td></tr>
<tr><td>Twice a month</td><td>$2,708.33</td><td>$65,000 ÷ 24 paychecks</td></tr>
<tr><td>Monthly</td><td>$5,416.67</td><td>$65,000 ÷ 12 months</td></tr>
<tr><td>Yearly</td><td>$65,000.00</td><td>The figure you started with</td></tr>
</tbody></table></div>
<p>Biweekly and twice-monthly are different schedules, not different amounts of work. Biweekly pay arrives 26 times a year, so two months each year have three paydays. Twice-monthly pay arrives 24 times a year, so each payment is larger: $2,708.33 instead of $2,500.00 for this salary.</p>

<h2>Working back from an hourly rate</h2>
<p>The reverse question, how to find hourly rate from salary, comes up when you are comparing an hourly offer against a salary or need a yearly number for a landlord, a lender or a visa application. You multiply instead of dividing.</p>
<p>At $22 an hour for a full-time year: $22 × 2,080 = <strong>$45,760.00 a year</strong>. Spread across the year, that is $880.00 a week, $1,760.00 every two weeks, $1,906.67 twice a month and $3,813.33 a month.</p>

<h2>Common salaries converted</h2>
<p>Here is the same 2,080-hour rule applied to a range of salaries, with the monthly figure the same salary produces.</p>
<div class="table-scroll"><table>
<thead><tr><th>Annual salary</th><th>Hourly rate</th><th>Monthly</th></tr></thead>
<tbody>
<tr><td>$30,000</td><td>$14.42</td><td>$2,500.00</td></tr>
<tr><td>$40,000</td><td>$19.23</td><td>$3,333.33</td></tr>
<tr><td>$50,000</td><td>$24.04</td><td>$4,166.67</td></tr>
<tr><td>$60,000</td><td>$28.85</td><td>$5,000.00</td></tr>
<tr><td>$75,000</td><td>$36.06</td><td>$6,250.00</td></tr>
<tr><td>$100,000</td><td>$48.08</td><td>$8,333.33</td></tr>
<tr><td>$125,000</td><td>$60.10</td><td>$10,416.67</td></tr>
<tr><td>$150,000</td><td>$72.12</td><td>$12,500.00</td></tr>
</tbody></table></div>

<h2>When 2,080 hours is the wrong number</h2>
<p>The rule is only as good as the assumption inside it. Three things change it. The first two raise the hourly rate you should quote, because the same salary is spread over fewer hours.</p>
<p><strong>Unpaid time off.</strong> Two weeks of unpaid vacation leave you 50 paid weeks, so 40 × 50 = 2,000 hours. A $65,000 salary is then $32.50 an hour, $1,300.00 a week and $2,600.00 every two weeks. Use 50 whenever your employer does not pay you for time off.</p>
<p><strong>Part-time hours.</strong> At 30 hours a week for 52 weeks you work 1,560 hours, so the same $65,000 salary is $41.67 an hour. This is the number to compare against an hourly offer, not the 40-hour figure.</p>
<p><strong>Overtime.</strong> Non-exempt workers get at least 1.5 times their regular rate for hours over 40 in a workweek. Someone on $22 an hour working 45 hours earns $880.00 for the first 40 hours plus $165.00 for the five overtime hours, $1,045.00 for the week. An exempt salaried job does not pay overtime, so at 50 hours a week it quietly lowers its own effective hourly rate. Being paid a salary does not by itself make you exempt: a salaried worker who is non-exempt still gets overtime.</p>

<h2>Run it for your own numbers</h2>
<p>The <a href="salary-to-hourly-calculator.html">salary to hourly calculator</a> does all of this at once. Enter your pay and how often you are paid, then set your hours per week and paid weeks per year, and it shows the hourly, daily, weekly, biweekly, twice-monthly, monthly and yearly amounts together. That is the fastest way to check a job offer, a freelance rate or a salary figure someone gave you, and every number comes from the same formula used above.</p>
<p>One caveat worth keeping in mind: all of these are gross amounts, before taxes and deductions. If you are budgeting rather than comparing rates, the <a href="paycheck-calculator.html">paycheck calculator</a> shows what actually lands in your account.</p>

<h2>Frequently asked questions</h2>
<div class="faq">
{faq}
</div>
<p class="note">Last reviewed: December 2026. Figures are estimates for planning and are gross pay, before taxes and deductions.</p>
</article>""",
        "faq": [
            ("How do I calculate my hourly rate from my salary?",
             "Divide your annual salary by the hours you work in a year. For a full-time schedule of 40 hours a week for 52 weeks that is 2,080 hours, so a $65,000 salary works out to $31.25 an hour. Use your own hours per week and paid weeks if they differ."),
            ("How many hours a year do I work at 40 hours a week?",
             "2,080 hours, which is 40 hours × 52 weeks. If you get two weeks of unpaid time off, use 50 paid weeks instead, which is 2,000 hours and gives a higher hourly rate for the same salary."),
            ("How do I turn an hourly wage into a yearly salary?",
             "Multiply the hourly rate by 2,080 for a full-time year. At $22 an hour that is $45,760.00 a year, or $3,813.33 a month and $1,760.00 every two weeks."),
            ("Is the hourly rate gross or take-home?",
             "Gross, before taxes and deductions. That is the right figure for comparing two jobs. For what you actually receive, run the same pay through the paycheck calculator instead."),
            ("Does 2,080 hours apply to part-time work?",
             "No. Divide by your own hours: 30 hours a week for 52 weeks is 1,560 hours, so a $65,000 salary works out to $41.67 an hour. This is the number to quote when you compare a part-time salary with an hourly offer."),
        ],
    },
    "how-much-to-save-each-month-for-a-goal.html": {
        "title": "How Much Should I Save Each Month to Reach a Goal? Tables by Deadline",
        "description": "Monthly savings needed for $5,000, $10,000, $20,000 and $50,000 goals over one to five years, what a 0% to 5% APY changes, and how much a head start or a late start is worth.",
        "related": "savings-goal-calculator.html",
        "published": "2026-12-15",
        "body": """<article class="prose">
<h1>How much should I save each month to reach a goal?</h1>
<p class="lede">To have $20,000 in five years, you need to put away about $302 a month in an account paying 4% APY, or $333 a month if the money earns nothing. The deadline moves that number far more than the interest rate does, and the tables below show by how much.</p>

<p>Most savings goals come down to the same three inputs: how much you need, by when, and what the money earns while it waits. A down payment, an emergency fund, a car you want to buy with cash, a wedding: the math does not care what the money is for. It only cares about the target, the number of months and the rate.</p>

<h2>The formula behind the numbers</h2>
<p>If the account paid no interest, the answer would be simple division: $20,000 over 60 months is $333.33 a month. Interest lowers that, because each deposit earns something for the months it sits in the account, and the earliest deposits earn the most.</p>
<p>The <a href="savings-goal-calculator.html">savings goal calculator</a> turns the APY into an equivalent monthly rate, assumes you deposit the same amount at the end of every month, and solves for the deposit that lands exactly on the goal. Money you already have saved grows at the same rate and counts toward the target. Every figure in this guide comes from that same calculation, so the tables match what the calculator shows.</p>

<h2>Monthly savings by goal and deadline</h2>
<p>This table starts from zero and assumes a 4% APY that holds for the whole period. Read across a row to see what stretching the deadline does.</p>
<div class="table-scroll"><table>
<thead><tr><th>Goal</th><th>1 year</th><th>2 years</th><th>5 years</th></tr></thead>
<tbody>
<tr><td>$5,000</td><td>$409.22</td><td>$200.60</td><td>$75.55</td></tr>
<tr><td>$10,000</td><td>$818.43</td><td>$401.19</td><td>$151.11</td></tr>
<tr><td>$20,000</td><td>$1,636.87</td><td>$802.39</td><td>$302.21</td></tr>
<tr><td>$50,000</td><td>$4,092.17</td><td>$2,005.97</td><td>$755.53</td></tr>
</tbody></table></div>
<p>The pattern is almost straight division. Doubling the time roughly halves the monthly amount, and interest shaves a little more off the longer horizons. A $10,000 goal in one year needs $818.43 a month at 4%, against $833.33 with no interest at all, a difference of about $15. Over five years the gap grows to $151.11 against $166.67.</p>
<p>That is the first useful takeaway. Over one to two years, the rate on your savings account is a small help. The real decision is how long you give yourself and how much of each paycheck you can commit.</p>

<h2>What the interest rate actually changes</h2>
<p>Here is a single goal, $20,000 in five years, run at different rates. The middle column is the total you put in yourself; the last column is what the bank adds.</p>
<div class="table-scroll"><table>
<thead><tr><th>APY</th><th>Monthly deposit</th><th>You deposit</th><th>Interest earned</th></tr></thead>
<tbody>
<tr><td>0%</td><td>$333.33</td><td>$20,000.00</td><td>$0.00</td></tr>
<tr><td>0.5%</td><td>$329.26</td><td>$19,755.76</td><td>$244.24</td></tr>
<tr><td>2%</td><td>$317.37</td><td>$19,041.91</td><td>$958.09</td></tr>
<tr><td>4%</td><td>$302.21</td><td>$18,132.63</td><td>$1,867.37</td></tr>
<tr><td>5%</td><td>$294.93</td><td>$17,695.53</td><td>$2,304.47</td></tr>
</tbody></table></div>
<p>Moving $20,000 of savings from an account paying 0.5% to one paying 4% saves you about $27 a month, or roughly $1,600 of your own money over five years. That is worth a few minutes of comparing accounts. It is not worth taking on risk: money you need on a fixed date in a few years generally belongs somewhere its value will not drop right before you need it.</p>
<p>Rates on savings accounts change with the market, so treat the APY you enter as a guess about the average over the whole period, not a promise. If rates fall halfway through, the plan above comes up short by a modest amount, and rerunning the calculator with the new rate tells you how much to add.</p>

<h2>How much a head start is worth</h2>
<p>Money you already have counts twice: once as part of the goal and again because it earns interest the whole time. Here is a $20,000 goal over three years at 4% APY with different amounts already saved.</p>
<div class="table-scroll"><table>
<thead><tr><th>Already saved</th><th>Monthly deposit</th><th>Total deposited</th><th>Interest earned</th></tr></thead>
<tbody>
<tr><td>$0</td><td>$524.37</td><td>$18,877.28</td><td>$1,122.72</td></tr>
<tr><td>$2,000</td><td>$465.38</td><td>$18,753.84</td><td>$1,246.16</td></tr>
<tr><td>$5,000</td><td>$376.91</td><td>$18,568.69</td><td>$1,431.31</td></tr>
<tr><td>$10,000</td><td>$229.45</td><td>$18,260.09</td><td>$1,739.91</td></tr>
</tbody></table></div>
<p>A $5,000 head start cuts the monthly amount from $524.37 to $376.91. Notice that the total deposited column barely moves: you still put in almost the same money overall. What changes is when you put it in, and that is exactly what makes a goal fit a monthly budget.</p>
<p>A tax refund, a bonus or the proceeds of selling something you no longer use can do a lot of work at the start of a plan. One lump sum early on lowers every monthly deposit that follows.</p>

<h2>The cost of starting late</h2>
<p>The flip side is waiting. Say you want $20,000 five years from now but do not start for a year. You now have four years instead of five, and at 4% the monthly amount rises from $302.21 to $385.47, about $83 more every month for the rest of the plan.</p>
<p>The fix does not have to be the full amount on day one. Starting at whatever you can manage, even half the target figure, and raising it when your pay goes up keeps the deadline within reach and leaves you less to catch up later.</p>

<h2>Picking a realistic target and deadline</h2>
<p>The most common reason a savings plan fails is not a bad rate. It is a monthly number that was never going to fit the budget. Work backward from what you can save, not only from the goal. If the table says $802 a month for a two-year goal and you can comfortably save $500, the calculator will tell you that the same goal takes a little over three years instead. That is a plan you can actually keep.</p>
<p>A few practical habits help the number stick. Set up an automatic transfer on payday so the saving happens before the spending. Keep goal money in a separate account so it is not mixed with everyday cash. And check in once or twice a year to rerun the numbers with your actual balance and current rate.</p>
<p>If the goal is a home, the down payment is only part of the picture. The <a href="home-affordability-calculator.html">home affordability calculator</a> shows what price range your income supports, which tells you how big the down payment target should be in the first place. If you are looking further out than five years, the <a href="compound-interest-calculator.html">compound interest calculator</a> shows how a steady monthly deposit grows over decades.</p>

<h2>Two details people forget</h2>
<p><strong>Interest is taxable.</strong> The IRS treats interest from savings accounts as taxable income, and banks generally report it on Form 1099-INT when it reaches $10 or more for the year. On $1,867 of interest spread over five years the tax is small, but it means the money you keep is a little less than the table shows unless the account is inside a tax-advantaged plan.</p>
<p><strong>Deposit insurance has a limit.</strong> The FDIC insures deposits at member banks up to $250,000 per depositor, per bank, for each ownership category, and the NCUA provides the same coverage at federally insured credit unions. Every goal in these tables sits well under that line, but it is worth checking that a new online bank is actually FDIC insured before you move money there.</p>

<h2>Frequently asked questions</h2>
<div class="faq">
{faq}
</div>
<p class="note">Last reviewed: December 2026. Figures assume a fixed APY, equal deposits at the end of each month and no taxes or fees. They are estimates for planning, not a guarantee of what any account will pay.</p>
</article>""",
        "faq": [
            ("How much do I need to save each month to have $10,000 in a year?",
             "About $818 a month at a 4% APY, or $833.33 if the money earns no interest. Over two years it drops to about $401 a month, and over five years to about $151 a month at the same rate."),
            ("Does a high-yield savings account make a big difference?",
             "It helps, but less than the deadline does. For a $20,000 goal over five years, a 4% APY instead of 0.5% lowers the monthly deposit from $329.26 to $302.21, saving about $1,600 of your own money over the whole period."),
            ("Should I count the money I already have?",
             "Yes. Existing savings count toward the goal and earn interest the whole time. With $5,000 already saved, a $20,000 goal over three years at 4% needs $376.91 a month instead of $524.37."),
            ("What happens if I start a year late?",
             "The same goal has to be reached in less time, so each deposit gets bigger. A $20,000 goal planned over five years at 4% needs $302.21 a month; squeezed into four years it needs $385.47 a month."),
            ("Do I pay tax on the interest my savings earn?",
             "Generally yes. The IRS treats savings account interest as taxable income, and banks usually send Form 1099-INT when you earn $10 or more in a year. The tables in this guide show interest before tax."),
        ],
    },
    "how-many-calories-should-i-eat-to-lose-weight.html": {
        "title": "How Many Calories Should I Eat to Lose Weight?",
        "description": "Daily calorie targets to lose 0.5 or 1 pound a week by weight, height, age and activity level, worked out with the Mifflin-St Jeor equation, plus why the number drops as you lose.",
        "related": "calorie-calculator.html",
        "published": "2026-12-18",
        "body": """<article class="prose">
<h1>How many calories should I eat to lose weight?</h1>
<p class="lede">There is no single number that works for everyone. Your target depends on your size, age, sex and how much you move, and it changes as the scale goes down.</p>

<p>The basic idea is simple. Your body burns a certain number of calories each day, and if you eat fewer than that, it makes up the difference from stored energy. The hard part is knowing roughly what that daily burn is. This guide shows the targets for a range of typical adults, worked out with the same equation the <a href="calorie-calculator.html">calorie calculator</a> on this site uses, and explains which inputs move the number the most.</p>

<h2>How the targets in this guide are worked out</h2>
<p>Every figure below starts with the Mifflin-St Jeor equation, which estimates your basal metabolic rate (BMR), the calories you burn at complete rest. For women it is 10 &times; weight in kilograms + 6.25 &times; height in centimeters &minus; 5 &times; age &minus; 161. For men the last term is +5 instead of &minus;161.</p>
<p>BMR is then multiplied by an activity factor to get your maintenance calories, the amount that keeps your weight steady. The factors run from 1.2 for little or no exercise to 1.9 for a physical job or training twice a day. Unless a table says otherwise, the examples use the light activity factor of 1.375, which fits someone who exercises one to three days a week.</p>
<p>To lose about half a pound a week, the targets subtract 250 calories a day from maintenance. To lose about a pound a week, they subtract 500. That follows the common rule of thumb that a pound of body fat holds roughly 3,500 calories. All results are rounded to the nearest 10 calories, as the calculator does, and no target goes below 1,200 calories a day for women or 1,500 for men, a common minimum without medical supervision.</p>

<h2>Targets for women by weight</h2>
<p>This table is for a 35-year-old woman who is 5 feet 4 inches tall and lightly active.</p>
<div class="table-scroll"><table>
<thead><tr><th>Weight</th><th>Maintain</th><th>Lose 0.5 lb a week</th><th>Lose 1 lb a week</th></tr></thead>
<tbody>
<tr><td>140 lb</td><td>1,810</td><td>1,560</td><td>1,310</td></tr>
<tr><td>160 lb</td><td>1,930</td><td>1,680</td><td>1,430</td></tr>
<tr><td>180 lb</td><td>2,060</td><td>1,810</td><td>1,560</td></tr>
<tr><td>200 lb</td><td>2,180</td><td>1,930</td><td>1,680</td></tr>
<tr><td>220 lb</td><td>2,310</td><td>2,060</td><td>1,810</td></tr>
<tr><td>240 lb</td><td>2,430</td><td>2,180</td><td>1,930</td></tr>
</tbody></table></div>
<p>Each extra 20 pounds adds about 120 to 130 calories to maintenance. A heavier body takes more energy to run and to move, which is also why people with more weight to lose can usually eat more and still lose at the same pace.</p>

<h2>Targets for men by weight</h2>
<p>The same setup for a 35-year-old man who is 5 feet 10 inches tall and lightly active.</p>
<div class="table-scroll"><table>
<thead><tr><th>Weight</th><th>Maintain</th><th>Lose 0.5 lb a week</th><th>Lose 1 lb a week</th></tr></thead>
<tbody>
<tr><td>160 lb</td><td>2,290</td><td>2,040</td><td>1,790</td></tr>
<tr><td>180 lb</td><td>2,420</td><td>2,170</td><td>1,920</td></tr>
<tr><td>200 lb</td><td>2,540</td><td>2,290</td><td>2,040</td></tr>
<tr><td>220 lb</td><td>2,670</td><td>2,420</td><td>2,170</td></tr>
<tr><td>240 lb</td><td>2,790</td><td>2,540</td><td>2,290</td></tr>
<tr><td>260 lb</td><td>2,920</td><td>2,670</td><td>2,420</td></tr>
</tbody></table></div>
<p>A 200-pound man in this example maintains his weight at about 2,540 calories and loses about a pound a week at 2,040. That is more food than many people expect from a weight-loss plan, and it is one reason generic advice like "eat 1,500 calories" fits some people and badly undershoots others.</p>

<h2>Activity changes the answer more than anything else</h2>
<p>Here is the 180-pound woman from the first table and the 200-pound man from the second, with only the activity level changed.</p>
<div class="table-scroll"><table>
<thead><tr><th>Activity level</th><th>Factor</th><th>Woman, 180 lb: maintain</th><th>Man, 200 lb: maintain</th></tr></thead>
<tbody>
<tr><td>Sedentary</td><td>1.2</td><td>1,800</td><td>2,220</td></tr>
<tr><td>Light</td><td>1.375</td><td>2,060</td><td>2,540</td></tr>
<tr><td>Moderate</td><td>1.55</td><td>2,320</td><td>2,870</td></tr>
<tr><td>Active</td><td>1.725</td><td>2,580</td><td>3,190</td></tr>
<tr><td>Very active</td><td>1.9</td><td>2,840</td><td>3,510</td></tr>
</tbody></table></div>
<p>Going from sedentary to very active adds about 1,040 calories a day for the woman and about 1,290 for the man. Weight, age and height move the number by tens or a few hundred calories; activity can move it by a thousand. For the 1-pound-a-week target, the woman's figure ranges from 1,300 when sedentary to 2,340 when very active.</p>
<p>That is also where most estimates go wrong. People tend to pick an activity level that describes their best week rather than a normal one. If you exercise three times a week but sit at a desk the rest of the time, the light setting is usually closer to the truth than moderate. When in doubt, pick the lower level and adjust after a few weeks of real results.</p>

<h2>Age lowers the number slowly</h2>
<p>The equation takes 5 calories off BMR for every year of age. After the activity factor, that works out to about 70 calories less per day for each decade. This table keeps the woman at 5 feet 4 inches, 180 pounds and light activity.</p>
<div class="table-scroll"><table>
<thead><tr><th>Age</th><th>BMR</th><th>Maintain</th><th>Lose 1 lb a week</th></tr></thead>
<tbody>
<tr><td>25</td><td>1,550</td><td>2,130</td><td>1,630</td></tr>
<tr><td>35</td><td>1,500</td><td>2,060</td><td>1,560</td></tr>
<tr><td>45</td><td>1,450</td><td>1,990</td><td>1,490</td></tr>
<tr><td>55</td><td>1,400</td><td>1,920</td><td>1,420</td></tr>
<tr><td>65</td><td>1,350</td><td>1,850</td><td>1,350</td></tr>
</tbody></table></div>
<p>The change is real but gradual. A woman at 55 needs about 210 fewer calories a day than she did at 25 for the same weight and activity. If eating the same way you always have now leads to slow weight gain, this is part of the reason.</p>

<h2>Why your target drops as you lose</h2>
<p>A calorie target is not something you set once. As your weight goes down, so does the energy your body needs. Take the 200-pound woman from the first table. She starts at a maintenance level of 2,180 calories and a 1-pound-a-week target of 1,680.</p>
<p>By the time she reaches 180 pounds, maintenance has fallen to 2,060. If she keeps eating 1,680, her daily deficit is now about 380 calories instead of 500, so she loses closer to three quarters of a pound a week. At 160 pounds, maintenance is 1,930 and the same 1,680 calories gives a deficit of only about 250, half the original pace. Nothing went wrong; the math simply moved.</p>
<p>Each pound lost lowers maintenance by roughly 6 calories a day at light activity. That is small week to week and adds up over months. Rerunning the calculator every 10 to 15 pounds keeps the target honest. Even then, real bodies adapt in ways a formula cannot fully capture, so if your weight stalls for three or four weeks on a target that should be working, the estimate is probably a little high for you.</p>

<h2>When the minimum kicks in</h2>
<p>For smaller, older or less active people, maintenance can already be close to the minimum. A 60-year-old woman who is 5 feet tall, weighs 130 pounds and is sedentary maintains her weight at about 1,300 calories a day. Subtracting 500 would put her at 800, far below the 1,200 floor, so the calculator holds the target at 1,200. In practice that means she can expect slower loss, and that adding activity does more for her than cutting food further.</p>
<p>Very low calorie diets can make it hard to get enough protein, vitamins and minerals, and they are usually done only with a doctor's guidance. If your numbers end up near the floor, a slower target is the safer choice.</p>

<h2>How fast is reasonable</h2>
<p>The CDC notes that people who lose weight gradually and steadily, about 1 to 2 pounds a week, are more successful at keeping it off. It also points out that losing even 5% to 10% of your body weight is likely to bring health benefits, such as improvements in blood pressure, cholesterol and blood sugar. For someone at 200 pounds, that is 10 to 20 pounds.</p>
<p>A pound a week is a 500-calorie daily gap, and two pounds is a 1,000-calorie gap. For many of the people in the tables above, a 1,000-calorie cut would hit the minimum, which is why this guide and the calculator stop at a pound a week. Half a pound a week takes longer but leaves more room in your day for food you actually want to eat, which tends to make a plan last.</p>
<p>It can help to check where you are first. The <a href="bmi-calculator.html">BMI calculator</a> shows your body mass index and the healthy weight range for your height, which gives you a sense of whether a 5% or 10% goal fits.</p>

<h2>Turning the number into a plan</h2>
<p>Start with an honest activity level and your current weight, and treat the result as a first guess. Track what you eat and weigh yourself at the same time of day a few times a week for three or four weeks. Daily weight bounces around with water and salt, so look at the trend rather than any single morning.</p>
<p>If the trend matches the target, keep going. If you are losing faster than planned and feel worn out, eat a little more. If nothing has moved after a month, take another 100 to 200 calories off or add some activity, and give it a few more weeks. Then rerun the numbers every 10 to 15 pounds.</p>
<p>If you are pregnant or breastfeeding, have diabetes or another medical condition, take medication that affects appetite or weight, or have a history of disordered eating, talk to a doctor or a registered dietitian before you set a calorie target.</p>

<h2>Frequently asked questions</h2>
<div class="faq">
{faq}
</div>
<p class="note">Last reviewed: December 2026. Figures use the Mifflin-St Jeor equation, the activity factors listed above, and deficits of 250 and 500 calories a day, rounded to the nearest 10 calories. They are estimates for healthy adults and general information only, not medical advice.</p>
</article>""",
        "faq": [
            ("How many calories should a woman eat to lose 1 pound a week?",
             "It depends on size, age and activity. A 35-year-old woman who is 5 feet 4 inches tall and lightly active needs about 1,430 calories a day at 160 pounds, 1,560 at 180 pounds and 1,680 at 200 pounds to lose about a pound a week."),
            ("How many calories should a man eat to lose 1 pound a week?",
             "For a 35-year-old man who is 5 feet 10 inches tall and lightly active, the target is about 1,920 calories a day at 180 pounds, 2,040 at 200 pounds and 2,170 at 220 pounds."),
            ("Is 1,200 calories a day enough?",
             "1,200 calories a day for women and 1,500 for men are common minimums without medical supervision, not starting points. Many adults lose weight steadily eating well above them, and going lower makes it hard to get enough nutrients."),
            ("Why did my weight loss slow down?",
             "As you lose weight, your body needs fewer calories, about 6 fewer a day for each pound lost at light activity. A 200-pound woman eating 1,680 calories has a 500-calorie deficit at first, but only about 250 by the time she reaches 160 pounds."),
            ("How fast should I try to lose weight?",
             "The CDC says people who lose about 1 to 2 pounds a week are more successful at keeping weight off. A pound a week, or a 500-calorie daily deficit, is a reasonable pace for most adults."),
        ],
    },
    "healthy-weight-for-my-height.html": {
        "title": "What Is a Healthy Weight for My Height? Chart for Adults",
        "description": "Healthy, overweight and obesity weight ranges in pounds for every height from 4 ft 10 in to 6 ft 6 in, worked out from CDC BMI categories, plus what a 5% or 10% weight loss does to BMI.",
        "related": "bmi-calculator.html",
        "published": "2026-12-22",
        "body": """<article class="prose">
<h1>What is a healthy weight for my height?</h1>
<p class="lede">For adults, a healthy weight is any weight that puts your body mass index between 18.5 and just under 25. In pounds, that range is wider than most people expect, and it moves by about 4 to 6 pounds for every inch of height.</p>

<p>Weight charts used to come from insurance tables with separate columns for small, medium and large frames. Today the standard US reference is BMI, and the CDC uses the same adult categories for men and women of every age from 20 up. Because BMI is just a ratio of weight to height, you can turn it around and get a weight range for any height. That is what the chart below does, using the same formula as the <a href="bmi-calculator.html">BMI calculator</a> on this site.</p>

<h2>How the chart is worked out</h2>
<p>In US units, BMI is 703 &times; weight in pounds &divide; height in inches squared. Solving for weight gives the pounds that match a given BMI at a given height. For someone who is 5 feet 4 inches, or 64 inches, one BMI point equals 64 &times; 64 &divide; 703, which is about 5.8 pounds. So a BMI of 25 at that height is about 145.6 pounds, and a BMI of 18.5 is about 107.8 pounds.</p>
<p>The CDC adult categories are underweight below 18.5, healthy weight from 18.5 to less than 25, overweight from 25 to less than 30, and obesity at 30 or more. The chart lists whole pounds and is rounded so that no weight falls into two columns: the healthy range starts at the first whole pound with a BMI of at least 18.5 and ends at the last whole pound below 25. The calculator rounds to the nearest pound instead, so its lower figure can be one pound lower than the chart for some heights.</p>

<h2>Healthy weight chart for adults</h2>
<div class="table-scroll"><table>
<thead><tr><th>Height</th><th>Healthy weight</th><th>Overweight</th><th>Obesity</th></tr></thead>
<tbody>
<tr><td>4&prime;10&Prime;</td><td>89 to 119 lb</td><td>120 to 143 lb</td><td>144+ lb</td></tr>
<tr><td>4&prime;11&Prime;</td><td>92 to 123 lb</td><td>124 to 148 lb</td><td>149+ lb</td></tr>
<tr><td>5&prime;0&Prime;</td><td>95 to 128 lb</td><td>129 to 153 lb</td><td>154+ lb</td></tr>
<tr><td>5&prime;1&Prime;</td><td>98 to 132 lb</td><td>133 to 158 lb</td><td>159+ lb</td></tr>
<tr><td>5&prime;2&Prime;</td><td>102 to 136 lb</td><td>137 to 164 lb</td><td>165+ lb</td></tr>
<tr><td>5&prime;3&Prime;</td><td>105 to 141 lb</td><td>142 to 169 lb</td><td>170+ lb</td></tr>
<tr><td>5&prime;4&Prime;</td><td>108 to 145 lb</td><td>146 to 174 lb</td><td>175+ lb</td></tr>
<tr><td>5&prime;5&Prime;</td><td>112 to 150 lb</td><td>151 to 180 lb</td><td>181+ lb</td></tr>
<tr><td>5&prime;6&Prime;</td><td>115 to 154 lb</td><td>155 to 185 lb</td><td>186+ lb</td></tr>
<tr><td>5&prime;7&Prime;</td><td>119 to 159 lb</td><td>160 to 191 lb</td><td>192+ lb</td></tr>
<tr><td>5&prime;8&Prime;</td><td>122 to 164 lb</td><td>165 to 197 lb</td><td>198+ lb</td></tr>
<tr><td>5&prime;9&Prime;</td><td>126 to 169 lb</td><td>170 to 203 lb</td><td>204+ lb</td></tr>
<tr><td>5&prime;10&Prime;</td><td>129 to 174 lb</td><td>175 to 209 lb</td><td>210+ lb</td></tr>
<tr><td>5&prime;11&Prime;</td><td>133 to 179 lb</td><td>180 to 215 lb</td><td>216+ lb</td></tr>
<tr><td>6&prime;0&Prime;</td><td>137 to 184 lb</td><td>185 to 221 lb</td><td>222+ lb</td></tr>
<tr><td>6&prime;1&Prime;</td><td>141 to 189 lb</td><td>190 to 227 lb</td><td>228+ lb</td></tr>
<tr><td>6&prime;2&Prime;</td><td>145 to 194 lb</td><td>195 to 233 lb</td><td>234+ lb</td></tr>
<tr><td>6&prime;3&Prime;</td><td>149 to 200 lb</td><td>201 to 240 lb</td><td>241+ lb</td></tr>
<tr><td>6&prime;4&Prime;</td><td>152 to 205 lb</td><td>206 to 246 lb</td><td>247+ lb</td></tr>
<tr><td>6&prime;5&Prime;</td><td>157 to 210 lb</td><td>211 to 253 lb</td><td>254+ lb</td></tr>
<tr><td>6&prime;6&Prime;</td><td>161 to 216 lb</td><td>217 to 259 lb</td><td>260+ lb</td></tr>
</tbody></table></div>
<p>Two things stand out. First, the range is broad. At 5 feet 4 inches, anything from 108 to 145 pounds counts as a healthy weight, a spread of 37 pounds. At 6 feet it runs from 137 to 184 pounds, a spread of 47. Two people of the same height can differ by 40 pounds and both sit in the same category.</p>
<p>Second, the bands get wider as height goes up. At 4 feet 10 inches, one BMI point is about 4.8 pounds; at 6 feet 6 inches it is about 8.7. That is why tall people often look surprisingly lean at a BMI of 26 or 27, and why a short person can move from healthy to overweight with a gain of just 10 or 15 pounds.</p>

<h2>Is the chart different for men and women?</h2>
<p>No. The CDC applies the same adult BMI categories regardless of sex, age or race, so the chart has a single set of columns. What differs is what a given BMI tends to mean. At the same BMI, women on average carry more body fat than men, and older adults tend to carry more fat than younger adults because muscle mass declines with age.</p>
<p>In practice, men and women end up at different places in the chart mostly because of height. The average man is several inches taller than the average woman, so his healthy range simply sits further down the table. A 5-foot-10 man and a 5-foot-10 woman have the same range: 129 to 174 pounds.</p>

<h2>What a small weight loss does to BMI</h2>
<p>People with a BMI above 25 often look at the gap between their weight and the top of the healthy range and decide the goal is out of reach. A more useful first target is a loss of 5% to 10% of body weight. The CDC notes that losing even that much is likely to bring health benefits, such as improvements in blood pressure, cholesterol and blood sugar. Here is what it does to BMI at two common heights.</p>
<div class="table-scroll"><table>
<thead><tr><th>Height and weight</th><th>BMI now</th><th>After 5% loss</th><th>After 10% loss</th></tr></thead>
<tbody>
<tr><td>5 ft 4 in, 160 lb</td><td>27.5</td><td>152 lb, BMI 26.1</td><td>144 lb, BMI 24.7</td></tr>
<tr><td>5 ft 4 in, 180 lb</td><td>30.9</td><td>171 lb, BMI 29.3</td><td>162 lb, BMI 27.8</td></tr>
<tr><td>5 ft 4 in, 200 lb</td><td>34.3</td><td>190 lb, BMI 32.6</td><td>180 lb, BMI 30.9</td></tr>
<tr><td>5 ft 4 in, 220 lb</td><td>37.8</td><td>209 lb, BMI 35.9</td><td>198 lb, BMI 34.0</td></tr>
<tr><td>5 ft 4 in, 240 lb</td><td>41.2</td><td>228 lb, BMI 39.1</td><td>216 lb, BMI 37.1</td></tr>
<tr><td>5 ft 10 in, 180 lb</td><td>25.8</td><td>171 lb, BMI 24.5</td><td>162 lb, BMI 23.2</td></tr>
<tr><td>5 ft 10 in, 200 lb</td><td>28.7</td><td>190 lb, BMI 27.3</td><td>180 lb, BMI 25.8</td></tr>
<tr><td>5 ft 10 in, 220 lb</td><td>31.6</td><td>209 lb, BMI 30.0</td><td>198 lb, BMI 28.4</td></tr>
<tr><td>5 ft 10 in, 240 lb</td><td>34.4</td><td>228 lb, BMI 32.7</td><td>216 lb, BMI 31.0</td></tr>
<tr><td>5 ft 10 in, 260 lb</td><td>37.3</td><td>247 lb, BMI 35.4</td><td>234 lb, BMI 33.6</td></tr>
</tbody></table></div>
<p>At 5 feet 4 inches, a 10% loss lowers BMI by a little over 3 points from a starting point near 30, and by about 4 points from 240 pounds. At 5 feet 10 inches the drop is a bit smaller in BMI terms for the same percentage, because each point is worth more pounds. A 200-pound man at that height who loses 10% goes from 28.7 to 25.8, about 6 pounds above the top of the healthy range.</p>
<p>The table also shows where category lines fall. At 5 feet 4 inches, obesity starts at 175 pounds, class 2 obesity (BMI 35) at 204 pounds and class 3 (BMI 40) at 234 pounds. At 5 feet 10 inches, the same lines are at 210, 244 and 279 pounds. Crossing one of them is not a health event in itself, but it does change how doctors talk about risk and which treatments they consider.</p>

<h2>Where the chart can mislead</h2>
<p>BMI only knows your height and weight. It cannot tell muscle from fat, so someone who lifts weights can land in the overweight column with little body fat. A 6-foot man who weighs 200 pounds has a BMI of 27.1, and for a muscular build that may describe a fit body rather than an excess of fat. The reverse also happens: an older adult who has lost muscle can show a healthy BMI while carrying more fat than the number suggests.</p>
<p>It also says nothing about where fat is stored. Fat around the abdomen carries more risk for type 2 diabetes and heart disease than fat on the hips and thighs, which is why a waist measurement is a useful companion to the chart. The CDC calls BMI a screening measure and says it should be considered alongside other factors, so treat the chart as a quick check rather than a verdict.</p>
<p>The chart is for adults only. For children and teens aged 2 to 19, BMI is compared with others of the same age and sex on CDC growth charts and reported as a percentile, and these adult columns do not apply.</p>

<h2>If you are below the healthy range</h2>
<p>Underweight gets less attention, but it matters too. At 5 feet 4 inches, a weight under 108 pounds puts BMI below 18.5. A low weight can be a sign that you are not getting enough energy or nutrients, and it can come with health problems of its own. Some people are naturally slim and healthy at the low end, but unexplained weight loss, or a weight that keeps drifting down, is worth raising with a doctor.</p>

<h2>Turning the chart into a goal</h2>
<p>Find your height in the chart and note where you sit today. If you are in the healthy column, the goal is usually to stay there, and the range gives you plenty of room. If you are above it, pick the 5% or 10% figure from your own weight as the first milestone, not the top of the healthy range. It is closer, it is where many of the health gains start, and you can reset the goal once you get there.</p>
<p>To see how long a goal like that might take, the <a href="calorie-calculator.html">calorie calculator</a> estimates how much to eat to lose about half a pound or a pound a week. Rerun the BMI calculator every 10 pounds or so to watch the number move, and talk to a doctor if you are pregnant, have a medical condition, or are not sure which weight is right for you.</p>

<h2>Frequently asked questions</h2>
<div class="faq">
{faq}
</div>
<p class="note">Last reviewed: December 2026. Figures use BMI = 703 &times; pounds &divide; inches squared and the CDC adult categories (healthy 18.5 to less than 25, overweight 25 to less than 30, obesity 30 or more), shown in whole pounds. They apply to adults 20 and older and are general information only, not medical advice.</p>
</article>""",
        "faq": [
            ('What is a healthy weight for a 5 foot 4 inch woman?',
             'Using the CDC adult BMI range of 18.5 to just under 25, a healthy weight at 5 feet 4 inches is about 108 to 145 pounds. The same range applies to men of that height.'),
            ('What is a healthy weight for a 5 foot 10 inch man?',
             'At 5 feet 10 inches, a healthy weight is about 129 to 174 pounds. Overweight starts at about 175 pounds and obesity at about 210 pounds.'),
            ('How many pounds is one BMI point?',
             'It depends on height. One BMI point is about 4.8 pounds at 4 feet 10 inches, 5.8 pounds at 5 feet 4 inches, 7.0 pounds at 5 feet 10 inches and 8.7 pounds at 6 feet 6 inches.'),
            ('Is the healthy weight range different for men and women?',
             'No. The CDC uses the same adult BMI categories for men and women of all ages. Women tend to carry more body fat than men at the same BMI, but the weight ranges in the chart are the same.'),
            ('Does the chart work for children?',
             'No. For ages 2 to 19, BMI is compared with children of the same age and sex on CDC growth charts and reported as a percentile. The adult categories in this chart do not apply.'),
        ],
    },
    "how-much-can-i-raise-my-gpa.html": {
        "title": "How Much Can I Raise My GPA in One Semester?",
        "description": "How far one semester can move a cumulative GPA after 30, 60 or 90 credits, the semester GPA you need to hit a target, and what an F or a retake really does.",
        "related": "gpa-calculator.html",
        "published": "2026-12-25",
        "body": """<article class="prose">
<h1>How much can I raise my GPA in one semester?</h1>
<p class="lede">It depends almost entirely on how many credits you already have. A strong semester can lift a freshman's GPA by a full point, while the same grades in senior year may move it by a quarter of a point or less.</p>

<p>A cumulative GPA is an average of every grade you have earned, weighted by credit hours. Each new semester is added to that average, so its pull shrinks as the pile of earlier credits grows. That is simple to say, but it is easy to underestimate how quickly the effect fades. The tables below put numbers on it, using the same formula as the <a href="gpa-calculator.html">GPA calculator</a> on this site.</p>

<h2>The formula behind every number here</h2>
<p>Grade points for a class are the grade value times the credit hours. On the standard 4.0 scale an A is 4.0, a B is 3.0, a C is 2.0 and an F is 0, with plus and minus grades in between. Your cumulative GPA is total grade points divided by total credits.</p>
<p>To see what a new semester does, multiply your current GPA by the credits you have completed. That is your existing pile of grade points. Add the points from the new semester and divide by all credits combined. A student with a 2.5 over 30 credits has 75 grade points. A 15-credit semester of straight A's adds 60 more, for 135 points over 45 credits, or exactly 3.0.</p>
<p>All examples assume a 15-credit semester, which is a typical full load at a US college, and the plain 4.0 scale with no weighting for honors or AP classes. Results are rounded to two decimals.</p>

<h2>What one semester of straight A's does</h2>
<p>This is the best case: a 4.0 in every class for a full 15-credit term. The table shows where your cumulative GPA lands afterward, depending on the GPA and credits you start with.</p>
<div class="table-scroll"><table>
<thead><tr><th>GPA now</th><th>After 30 credits</th><th>After 60 credits</th><th>After 90 credits</th></tr></thead>
<tbody>
<tr><td>2.0</td><td>2.67</td><td>2.40</td><td>2.29</td></tr>
<tr><td>2.5</td><td>3.00</td><td>2.80</td><td>2.71</td></tr>
<tr><td>3.0</td><td>3.33</td><td>3.20</td><td>3.14</td></tr>
<tr><td>3.3</td><td>3.53</td><td>3.44</td><td>3.40</td></tr>
</tbody></table></div>
<p>Read across any row and the gain shrinks. A student at 2.0 after one year (30 credits) can reach 2.67 with a perfect semester, a jump of two thirds of a point. After three years (90 credits) the same perfect semester only reaches 2.29. The grades are identical; the difference is that the new 15 credits are a third of the total in one case and a seventh of a far larger total in the other.</p>
<p>The first semester is the extreme case. After just 15 credits, a 2.0 student who earns straight A's next term finishes at 3.0, a full point higher, because the new grades count exactly as much as the old ones.</p>
<p>Straight A's are also not what most people should plan around. With a more realistic 3.5 semester, a 2.5 student moves to 2.83 after 30 credits, 2.70 after 60 and 2.64 after 90. A 3.0 student moves to 3.17, 3.10 and 3.07.</p>

<h2>The semester GPA you need to hit a target</h2>
<p>The more useful question is usually the reverse: you have a number to reach, such as a 3.0 for a scholarship or a 2.0 to stay in good standing, and want to know what grades it takes. Rearranging the formula gives the GPA you need over the next block of credits:</p>
<p>Needed GPA = (target &times; total credits after the term &minus; current GPA &times; credits so far) &divide; new credits.</p>
<p>Here is what that works out to over one, two and three 15-credit semesters (terms). Anything above 4.0 cannot be reached on an unweighted scale.</p>
<div class="table-scroll"><table>
<thead><tr><th>Starting point and goal</th><th>1 term</th><th>2 terms</th><th>3 terms</th></tr></thead>
<tbody>
<tr><td>2.7 after 30 credits, goal 3.0</td><td>3.60</td><td>3.30</td><td>3.20</td></tr>
<tr><td>2.7 after 60 credits, goal 3.0</td><td>Not possible</td><td>3.60</td><td>3.40</td></tr>
<tr><td>2.7 after 90 credits, goal 3.0</td><td>Not possible</td><td>3.90</td><td>3.60</td></tr>
<tr><td>3.2 after 30 credits, goal 3.5</td><td>Not possible</td><td>3.80</td><td>3.70</td></tr>
<tr><td>3.2 after 60 credits, goal 3.5</td><td>Not possible</td><td>Not possible</td><td>3.90</td></tr>
<tr><td>1.8 after 30 credits, goal 2.0</td><td>2.40</td><td>2.20</td><td>2.13</td></tr>
<tr><td>1.8 after 60 credits, goal 2.0</td><td>2.80</td><td>2.40</td><td>2.27</td></tr>
</tbody></table></div>
<p>Two patterns are worth noticing. First, timing matters more than effort. Going from 2.7 to 3.0 takes a 3.60 semester as a sophomore, but at 60 credits it cannot be done in one term at all, and at 90 credits it takes two semesters averaging 3.90. If you are close to a cutoff, the cheapest time to fix it is now.</p>
<p>Second, spreading the goal out makes it far more realistic. The student at 2.7 with 30 credits needs a 3.60 to hit 3.0 in one term, which is mostly A's, but only a 3.20 if they give it three semesters, which is mostly B+ and B work with a few A's. Small targets of a tenth or two are reachable for nearly everyone; jumps of half a point late in a degree usually are not.</p>

<h2>What one bad grade costs</h2>
<p>The same math works in reverse, and it is gentler than many students fear. Take a student with a 3.5 cumulative GPA after 60 credits who takes five 3-credit classes. With A's in all five, the semester GPA is 4.0 and the cumulative GPA rises to 3.60. Swap one A for a C and the semester drops to 3.60, the cumulative GPA to 3.52. Even an F in that one class leaves a 3.20 semester and a 3.44 cumulative GPA.</p>
<p>Earlier in college the damage is larger. With the same grades after only 15 credits, an F in one class pulls the cumulative GPA to 3.35 instead of 3.75. Credit hours matter too: an F in a 4-credit lab science weighs a third more than an F in a 3-credit class, so the heaviest courses are the ones to protect.</p>

<h2>Retakes and grade replacement</h2>
<p>Retaking a class is often the fastest single fix, but how much it helps depends on your school's policy. Under grade replacement, the new grade takes the old one's place in the GPA. Under averaging, both attempts stay on the record and both count.</p>
<p>Consider a student with a 2.6 GPA over 45 credits, which is 117 grade points, including an F in a 3-credit class. Retaking that class and earning an A adds 12 points. With grade replacement, the F's zero points and its 3 credits drop out, so the GPA becomes 129 &divide; 45 = 2.87. With averaging, both attempts count, so it becomes 129 &divide; 48 = 2.69. That is a gain of about 0.27 versus 0.09 from the same A.</p>
<p>Replacing a C instead of an F helps less, because a C already carried 6 points: the GPA goes to 2.73 under replacement and still 2.69 under averaging. In other words, retakes pay off most for failed classes and much less for passed ones.</p>
<p>If you receive federal student aid, there is a second rule to know. According to the Federal Student Aid handbook, aid can pay for retaking a failed class, but a class you already passed can be retaken with federal aid only once. Schools also decide how retakes count toward satisfactory academic progress, so check with the financial aid office before you register.</p>

<h2>Why the 2.0 line matters for aid</h2>
<p>Federal Student Aid requires every school to have a satisfactory academic progress policy, and the school reviews it at least once a year. For a program longer than two academic years, the federal rules require that at the end of the second academic year you have at least a C average, or its equivalent, or an academic standing consistent with your school's requirements for graduation. Many schools set that standard as a 2.0 cumulative GPA, along with a minimum share of attempted credits that you actually complete.</p>
<p>The details, including appeals and probation periods, are set by each school, so read your own school's policy. The math above still applies: a 1.8 student after 30 credits needs a 2.40 semester to get back to 2.0 in one term, while waiting until 60 credits pushes that to 2.80.</p>

<h2>How to plan your own semester</h2>
<p>Start with your transcript. Find your cumulative GPA and the credits that count toward it, which may be fewer than total credits if you have pass/fail classes or transfer credit that carries no grade. Then open the <a href="gpa-calculator.html">GPA calculator</a>, enter those two numbers in the optional cumulative fields, and try different grade mixes for the classes you are taking.</p>
<p>Work from the target back to the grades. If you need a 3.40 semester, try a mix like two A's and three B's across five 3-credit classes, which gives exactly 3.40, and see whether that looks realistic for your schedule. If a grade is shown as a percentage on your syllabus, the <a href="percentage-calculator.html">percentage calculator</a> can tell you what score you need on the final to stay in a given letter range.</p>
<p>Finally, remember that your school's own scale wins. Some count an A+ as 4.3, some leave out plus and minus grades, and graduate programs often recalculate GPA on their own terms. The averages work the same way, but the inputs can differ.</p>

<h2>Frequently asked questions</h2>
<div class="faq">
{faq}
</div>
<p class="note">Last reviewed: December 2026. Figures use an unweighted 4.0 scale (A 4.0, B 3.0, C 2.0, F 0), 15-credit semesters and the formula cumulative GPA = total grade points &divide; total credits, rounded to two decimals. Retake and financial aid rules vary by school; this is general information only.</p>
</article>""",
        "faq": [
            ('Can you raise your GPA by a full point in one semester?',
             'Only very early. After one 15-credit semester, a 2.0 student who earns all A grades in the next 15 credits reaches 3.0. After 30 credits the same perfect semester reaches 2.67, and after 60 credits only 2.40.'),
            ('What GPA do I need this semester to get a 3.0?',
             'Multiply 3.0 by your total credits after this term, subtract your current GPA times your completed credits, and divide by the credits you take this term. With a 2.7 over 30 credits and 15 new credits, you need a 3.60.'),
            ('How much does one F lower my GPA?',
             'It depends on how many credits you have. For a 3.5 student with 60 credits taking five 3-credit classes, one F and four A grades give a 3.44 cumulative GPA instead of 3.60. After only 15 credits the same F leaves 3.35 instead of 3.75.'),
            ('Does retaking a class replace the grade?',
             'At many schools it does, but some average both attempts. Replacing an F with an A raises a 2.6 over 45 credits to about 2.87; averaging the two attempts raises it only to about 2.69.'),
            ('What GPA do I need to keep federal financial aid?',
             'For programs longer than two academic years, federal rules require at least a C average, or the equivalent, by the end of the second academic year, or an academic standing consistent with the school\'s requirements for graduation. Most schools use a 2.0 cumulative GPA, but each school sets its own policy.'),
        ],
    },
    "how-much-do-extra-mortgage-payments-save.html": {
        "title": "How Much Do Extra Mortgage Payments Save?",
        "description": "What paying $50 to $1,000 extra a month does to a $350,000 mortgage at 6.5%: years cut, interest saved, biweekly payments, lump sums and earlier PMI removal.",
        "related": "mortgage-calculator.html",
        "published": "2026-12-29",
        "body": """<article class="prose">
<h1>How much do extra mortgage payments save?</h1>
<p class="lede">More than most people expect, and most of it comes from paying early. On a $350,000 loan at 6.5%, an extra $200 a month cuts about six years off a 30-year mortgage and saves roughly $108,000 in interest.</p>

<p>Extra payments are one of the few money moves where the return is known in advance. Every dollar you send above the required payment lowers the balance, and every later month's interest is charged on that smaller balance. The saving is equal to your mortgage rate, with no market risk. The catch is that the money is locked in the house until you sell or refinance, so it is worth knowing exactly what you get before you commit.</p>
<p>All figures below come from a month-by-month amortization using the same formula as the <a href="mortgage-calculator.html">mortgage calculator</a> on this site. Unless a table says otherwise, the example is a $350,000 fixed-rate loan at 6.5% for 30 years. The regular principal and interest payment is $2,212.24, and paid on schedule the loan costs $446,406 in interest. Taxes, insurance and PMI are left out, because extra payments do not change them.</p>

<h2>How an extra payment works</h2>
<p>Each month, interest is the balance times one twelfth of the annual rate. At 6.5% on $350,000 that is $1,895.83 in the first month, so only $316 of the $2,212 payment reduces the balance. This is why the early years feel so slow: most of the payment is interest.</p>
<p>An extra $200 in that first month goes entirely to principal. It is worth $200 of balance, but it also removes $1.08 of interest from next month, and from every month after that, until the loan is gone. Those small amounts compound over decades. The extra dollars do not lower your required payment on a standard fixed-rate loan. Instead, the loan ends sooner.</p>

<h2>What different extra amounts do</h2>
<p>This table adds the same extra amount every month, starting with the first payment, and runs the loan to zero.</p>
<div class="table-scroll"><table>
<thead><tr><th>Extra per month</th><th>Paid off in</th><th>Total interest</th><th>Interest saved</th></tr></thead>
<tbody>
<tr><td>$0</td><td>30 yr</td><td>$446,406</td><td>-</td></tr>
<tr><td>$50</td><td>28 yr 1 mo</td><td>$412,324</td><td>$34,081</td></tr>
<tr><td>$100</td><td>26 yr 6 mo</td><td>$383,779</td><td>$62,627</td></tr>
<tr><td>$200</td><td>23 yr 10 mo</td><td>$338,309</td><td>$108,097</td></tr>
<tr><td>$300</td><td>21 yr 9 mo</td><td>$303,412</td><td>$142,994</td></tr>
<tr><td>$500</td><td>18 yr 7 mo</td><td>$252,803</td><td>$193,603</td></tr>
<tr><td>$1,000</td><td>13 yr 10 mo</td><td>$180,452</td><td>$265,954</td></tr>
</tbody></table></div>
<p>Even $50 a month takes almost two years off the loan. The returns are not quite linear, though. Doubling from $100 to $200 adds about $45,000 of savings, while going from $500 to $1,000 adds about $72,000 on twice the money. Each extra dollar still saves interest at 6.5%, but there are fewer years left for it to work.</p>
<p>It also helps to compare what you put in with what you save. At $200 a month for the 286 months the loan now lasts, you pay $57,200 in extra principal and avoid $108,097 of interest. At $100 a month, $31,800 of extra payments saves $62,627. You are not paying money away; you are paying your own balance sooner and skipping the interest on it.</p>

<h2>The rate changes the size of the saving</h2>
<p>The higher your rate, the more each extra dollar is worth. Here is the same $350,000 loan with $200 extra a month at three rates.</p>
<div class="table-scroll"><table>
<thead><tr><th>Rate</th><th>Regular payment</th><th>Paid off in</th><th>Interest saved</th></tr></thead>
<tbody>
<tr><td>5.5%</td><td>$1,987</td><td>24 yr 2 mo</td><td>$83,057</td></tr>
<tr><td>6.5%</td><td>$2,212</td><td>23 yr 10 mo</td><td>$108,097</td></tr>
<tr><td>7.5%</td><td>$2,447</td><td>23 yr 5 mo</td><td>$137,214</td></tr>
</tbody></table></div>
<p>The time saved is similar at every rate, about six years, but the dollars saved rise sharply. At 7.5% the same $200 a month saves about $54,000 more than at 5.5%. If you locked in a rate well under 4%, the math is much weaker, and money in a high-yield savings account or a 401(k) with a match may do more for you.</p>

<h2>Early money counts the most</h2>
<p>A lump sum, such as a tax refund or a bonus, shows the timing effect clearly. This table puts a single $10,000 payment on the same loan at different points and then returns to the regular payment.</p>
<div class="table-scroll"><table>
<thead><tr><th>One-time $10,000 paid</th><th>Paid off in</th><th>Time saved</th><th>Interest saved</th></tr></thead>
<tbody>
<tr><td>First month</td><td>27 yr 7 mo</td><td>2 yr 5 mo</td><td>$54,391</td></tr>
<tr><td>Start of year 6</td><td>28 yr 3 mo</td><td>1 yr 9 mo</td><td>$37,553</td></tr>
<tr><td>Start of year 11</td><td>28 yr 9 mo</td><td>1 yr 3 mo</td><td>$24,932</td></tr>
<tr><td>Start of year 21</td><td>29 yr 4 mo</td><td>8 mo</td><td>$8,638</td></tr>
</tbody></table></div>
<p>The same $10,000 is worth more than five times as much in the first month as in year 21. Early in the loan, a dollar of principal avoids 30 years of interest; late in the loan, it avoids only a few. If you plan to prepay at all, the first ten years are when it pays off most.</p>

<h2>Biweekly payments</h2>
<p>Paying half your payment every two weeks is a popular way to prepay without noticing. A year has 52 weeks, so you make 26 half payments, which equals 13 full payments instead of 12. That one extra payment a year works out to $184.35 a month on this loan. Spread evenly, it pays the loan off in about 24 years and 2 months and saves about $101,800 in interest.</p>
<p>You do not need a special program to get this result. Some lenders and outside companies charge setup or per-payment fees for biweekly plans, and some hold the half payments until a full payment is collected, so the money does not reach principal any sooner. Dividing your monthly payment by 12 and adding that amount each month gives almost the same saving with no fees.</p>

<h2>Paying off a 30-year loan in 15 years</h2>
<p>To turn this 30-year loan into a 15-year payoff at the same 6.5% rate, you would add about $837 a month, for a total of $3,049. Interest falls to $198,798, which is $247,608 less than paying on schedule. Lenders usually price 15-year loans at a lower rate than 30-year loans, so if you are sure you can afford the higher payment, a 15-year loan from the start would save even more.</p>
<p>The advantage of keeping the 30-year loan and prepaying is flexibility. If you lose a job or have a large medical bill, you can stop the extra payments and fall back to $2,212. With a 15-year loan, the higher payment is required every month.</p>

<h2>Extra payments can end PMI sooner</h2>
<p>With less than 20% down on a conventional loan, you usually pay private mortgage insurance. The Consumer Financial Protection Bureau explains that under federal law you can ask your servicer to cancel PMI once your balance reaches 80% of the home's original value, and it must end automatically when the balance is scheduled to reach 78%, as long as you are current on payments. The automatic date follows the original schedule, but the request date moves up when you prepay.</p>
<p>Take a $400,000 home bought with 10% down, a $360,000 loan at 6.5%. Paying on schedule, the balance reaches the 80% mark ($320,000) after 7 years and 11 months, and the automatic 78% date is 9 years and 1 month away. With $200 extra a month you reach 80% in 5 years and 4 months, and with $500 extra in 3 years and 8 months. Your servicer may require a good payment history and sometimes an appraisal, so ask for its rules in writing.</p>

<h2>Before you send extra money</h2>
<p>Check your loan documents for a prepayment penalty. They are uncommon today. CFPB rules allow them only on certain fixed-rate qualified mortgages, and only during the first three years of the loan. Next, make sure the extra goes to principal. Many servicers have a separate box or online option for additional principal; if you just send more money, it may be held or applied to next month's payment instead. Check your next statement to confirm the balance dropped by the full amount.</p>
<p>Then look at the rest of your finances. Prepaying a 6.5% mortgage makes less sense while you carry credit card debt at 20% or more, skip a 401(k) employer match or have no emergency fund. Home equity is hard to get back out quickly. The <a href="credit-card-payoff-calculator.html">credit card payoff calculator</a> and the <a href="savings-goal-calculator.html">savings goal calculator</a> can help you see whether those come first.</p>
<p>Finally, ask your servicer about a recast if you plan to make one large payment. A recast keeps the same rate and end date but recalculates a lower monthly payment from the new balance, usually for a fee. It saves less interest than keeping the old payment, but it lowers your monthly bill.</p>

<h2>Run your own numbers</h2>
<p>Open the <a href="mortgage-calculator.html">mortgage calculator</a> and enter your current balance as the loan amount, your rate and the years left on the loan. The schedule shows how much of each year's payments goes to interest. To estimate the effect of prepaying, compare the total interest for your remaining term with a shorter term: the extra payment needed to pay off by that date is the difference between the two monthly payments.</p>

<h2>Frequently asked questions</h2>
<div class="faq">
{faq}
</div>
<p class="note">Last reviewed: December 2026. Figures assume a fixed-rate loan, monthly compounding, payments made on time and extra payments applied to principal the month they are paid. Main example: $350,000 at 6.5% for 30 years. Taxes, insurance, PMI and any tax deduction for mortgage interest are not included. This is general information, not financial advice.</p>
</article>""",
        "faq": [
            ('How much does an extra $100 a month save on a mortgage?',
             'On a $350,000 30-year loan at 6.5%, an extra $100 a month from the start pays the loan off in 26 years and 6 months instead of 30 and saves about $62,600 in interest.'),
            ('Is it better to make extra mortgage payments early or later?',
             'Early. A single $10,000 payment in the first month of a $350,000 loan at 6.5% saves about $54,400 in interest, while the same payment at the start of year 21 saves about $8,600.'),
            ('Do biweekly mortgage payments really save money?',
             'Yes, because 26 half payments equal 13 full payments a year. On a $350,000 loan at 6.5% that saves about $101,800 and takes nearly six years off. Adding one twelfth of your payment each month gives almost the same result without program fees.'),
            ('Do extra payments lower my monthly mortgage payment?',
             'Not on a standard fixed-rate loan. The required payment stays the same and the loan ends sooner. To lower the payment after a large prepayment, ask your servicer about a recast.'),
            ('Should I pay off my mortgage early or invest?',
             'Extra payments earn a guaranteed return equal to your mortgage rate. Most people should first pay off high-interest debt, build an emergency fund and get any 401(k) match. After that, the higher your mortgage rate, the stronger the case for prepaying.'),
        ],
    },
    "how-much-to-tip.html": {
        "title": "How Much Should You Tip? 15%, 18% and 20% in Dollars",
        "description": "Tip amounts at 15%, 18% and 20% for common bills, whether to tip before or after sales tax, splitting a check, service charges and how tipped pay works.",
        "related": "tip-calculator.html",
        "published": "2027-01-01",
        "body": """<article class="prose">
<h1>How much should you tip?</h1>
<p class="lede">For table service in the US, most people tip between 15% and 20% of the bill. On a $50 dinner that is $7.50 to $10. The harder questions are what to tip on, how to split it and when a tip is already included.</p>

<p>No law sets a tip percentage, and no federal agency publishes one. What the law does cover is how tips are paid to workers, how they are taxed and how a tip differs from a service charge. This guide puts the common percentages into dollars, works through the small decisions that change the amount, and explains the rules that sit behind the number on the receipt.</p>
<p>The figures below are computed with the same formula as the <a href="tip-calculator.html">tip calculator</a> on this site: the tip is the bill times the percentage, and the total is the bill plus the tip. Amounts are rounded to the cent.</p>

<h2>Tip amounts for common bills</h2>
<p>This table shows the tip alone, not the total, for the three percentages people use most often at sit-down restaurants.</p>
<div class="table-scroll"><table>
<thead><tr><th>Bill</th><th>15% tip</th><th>18% tip</th><th>20% tip</th></tr></thead>
<tbody>
<tr><td>$20</td><td>$3.00</td><td>$3.60</td><td>$4.00</td></tr>
<tr><td>$35</td><td>$5.25</td><td>$6.30</td><td>$7.00</td></tr>
<tr><td>$50</td><td>$7.50</td><td>$9.00</td><td>$10.00</td></tr>
<tr><td>$75</td><td>$11.25</td><td>$13.50</td><td>$15.00</td></tr>
<tr><td>$100</td><td>$15.00</td><td>$18.00</td><td>$20.00</td></tr>
<tr><td>$150</td><td>$22.50</td><td>$27.00</td><td>$30.00</td></tr>
<tr><td>$250</td><td>$37.50</td><td>$45.00</td><td>$50.00</td></tr>
</tbody></table></div>
<p>The gap between 15% and 20% is small on a lunch bill, $1 on $20, and grows with the check. On $250 it is $12.50. That is worth keeping in mind for large group dinners, where the difference can matter more to the server than to any one person at the table.</p>

<h2>Doing it in your head</h2>
<p>You do not need a phone for a quick tip. To find 10%, move the decimal point one place to the left: 10% of $64.80 is $6.48. Double that for 20%, which gives $12.96. For 15%, take the 10% figure and add half of it again, so $6.48 plus $3.24 is $9.72.</p>
<p>Rounding the bill first makes this easier and costs very little. Treat $64.80 as $65 and 20% becomes $13. For 18%, a fair shortcut is 20% minus a little, or 10% plus 8%, whichever is easier for the numbers in front of you.</p>

<h2>Before tax or after tax</h2>
<p>Etiquette guides often say to tip on the pre-tax amount, since sales tax goes to the state, not the restaurant. Many card terminals and printed tip suggestions, however, calculate the percentage on the total including tax. The difference is real but modest. Here it is for an $80 meal at a 20% tip and four sales tax rates.</p>
<div class="table-scroll"><table>
<thead><tr><th>Sales tax</th><th>Tip on $80</th><th>Tip on bill with tax</th><th>Difference</th></tr></thead>
<tbody>
<tr><td>4%</td><td>$16.00</td><td>$16.64</td><td>$0.64</td></tr>
<tr><td>6%</td><td>$16.00</td><td>$16.96</td><td>$0.96</td></tr>
<tr><td>8%</td><td>$16.00</td><td>$17.28</td><td>$1.28</td></tr>
<tr><td>10%</td><td>$16.00</td><td>$17.60</td><td>$1.60</td></tr>
</tbody></table></div>
<p>At a 20% tip, tipping on the after-tax amount adds one fifth of the sales tax, so on an $80 meal at these rates it stays under two dollars. Either choice is reasonable. What matters more is to notice which one a terminal or receipt is using, so you are not surprised by the result. If you enter the subtotal in the <a href="tip-calculator.html">tip calculator</a>, you get the pre-tax figure; enter the total with tax for the other.</p>
<p>The same question comes up with coupons and discounts. If a $20-off coupon brings an $80 meal down to $60, a 20% tip on the discounted price is $12, while 20% of the original price is $16. The server did the same work either way, which is why many people tip on the price before the discount.</p>

<h2>Splitting the check</h2>
<p>When a group splits a bill evenly, the per-person amount rarely comes out to a whole dollar. The calculator on this site has an option to round each share up, which raises the tip slightly. This table uses a $137.60 bill with a 20% tip.</p>
<div class="table-scroll"><table>
<thead><tr><th>People</th><th>Exact share</th><th>Rounded up</th><th>Actual tip</th></tr></thead>
<tbody>
<tr><td>2</td><td>$82.56</td><td>$83.00</td><td>20.6%</td></tr>
<tr><td>3</td><td>$55.04</td><td>$56.00</td><td>22.1%</td></tr>
<tr><td>4</td><td>$41.28</td><td>$42.00</td><td>22.1%</td></tr>
<tr><td>6</td><td>$27.52</td><td>$28.00</td><td>22.1%</td></tr>
</tbody></table></div>
<p>The exact tip would be $27.52. Rounding up each share turns it into $28.40 for two people and $30.40 for three, four or six, which is about $3 more in total for the group. It saves a lot of change counting and Venmo requests for cents, and the server receives a little more.</p>
<p>Some restaurants add an automatic charge for larger parties. Before you split, read the receipt for a line marked gratuity or service charge so the group does not tip twice.</p>

<h2>Service charges are not tips</h2>
<p>A tip is voluntary. The customer decides whether to leave one and how much. A service charge is set by the business and added to the bill, even when it is labeled gratuity. The Department of Labor says a compulsory charge for service, such as 15% of the bill, is not a tip under the Fair Labor Standards Act. The IRS treats it the same way for tax purposes: it is wages paid by the employer, not tip income.</p>
<p>In practice this means the business decides how that money is shared with staff. If you want to be sure your server gets something extra, you can leave a tip on top, but you are not expected to pay a full percentage twice. Some restaurants now list a kitchen fee, health fee or similar surcharge. These are charges, not tips, and a restaurant can tell you how they are used if you ask.</p>

<h2>How tipped pay works</h2>
<p>Tips make up a large part of pay for many servers and bartenders because of the federal tip credit. Under the FLSA, an employer may pay a tipped employee a cash wage as low as $2.13 an hour and count up to $5.12 an hour of tips toward the $7.25 federal minimum wage. If tips plus the cash wage fall short of $7.25 for the workweek, the employer must make up the difference. Many states set a higher cash wage, and some do not allow a tip credit at all, so the picture varies from place to place.</p>
<p>Employers may not keep any part of an employee's tips, and managers and supervisors generally cannot take a share of a tip pool. An employer may deduct the card processing fee on tips paid by card, but no more than that fee. For a worker paid at the federal tipped minimum, a $10 tip on a table is close to five hours of cash wages.</p>
<p>Tips are taxable income to the person who receives them. The IRS requires employees to report tips to their employer when they receive $20 or more in a month. For 2025 returns, a new federal deduction lets eligible workers deduct up to $25,000 of qualified tips, which the IRS defines as voluntary cash or charged tips. It starts to phase out above $150,000 of modified adjusted gross income, or $300,000 for joint filers, and it is available whether or not you itemize. It lowers federal income tax only. If you earn tips, the <a href="paycheck-calculator.html">paycheck calculator</a> can help you estimate take-home pay on your base wage.</p>

<h2>What tipping costs over a year</h2>
<p>Small percentage choices add up for people who eat out often. This table assumes one $60 restaurant meal a week, 52 weeks a year.</p>
<div class="table-scroll"><table>
<thead><tr><th>Tip rate</th><th>Tip per meal</th><th>Tips per year</th><th>vs 15%</th></tr></thead>
<tbody>
<tr><td>15%</td><td>$9.00</td><td>$468.00</td><td>-</td></tr>
<tr><td>18%</td><td>$10.80</td><td>$561.60</td><td>+$93.60</td></tr>
<tr><td>20%</td><td>$12.00</td><td>$624.00</td><td>+$156.00</td></tr>
<tr><td>22%</td><td>$13.20</td><td>$686.40</td><td>+$218.40</td></tr>
</tbody></table></div>
<p>Moving from 15% to 20% costs about $3 a week in this example. If you are trying to trim a food budget, eating out one fewer time a month saves more than cutting the tip, and it does not come out of anyone's wages. When you plan a dining budget, count the tip and the tax as part of the meal price. The <a href="percentage-calculator.html">percentage calculator</a> helps if you want to see what share of your spending goes to restaurants.</p>

<h2>Run your own numbers</h2>
<p>Open the <a href="tip-calculator.html">tip calculator</a>, enter the bill, pick a percentage and set the number of people. It shows the tip, the total and each person's share, plus a comparison from 10% to 25% so you can see the range at a glance. Turn on rounding if you want everyone to pay a whole-dollar amount.</p>

<h2>Frequently asked questions</h2>
<div class="faq">
{faq}
</div>
<p class="note">Last reviewed: January 2027. Tip amounts are the bill times the tip rate, rounded to the cent. Split examples round each share up to the next whole dollar. Wage and tax rules are federal; state minimum wages and tip credit rules differ. This is general information, not financial or tax advice.</p>
</article>""",
        "faq": [
            ('How much is a 20% tip on $50?',
             'A 20% tip on $50 is $10, for a total of $60. At 15% the tip is $7.50 and at 18% it is $9.00.'),
            ('Should I tip on the total before or after tax?',
             'Tipping on the pre-tax subtotal is common advice, but many card terminals use the total with tax. At a 20% tip the difference is one fifth of the sales tax: $1.28 on an $80 meal with 8% tax.'),
            ('Do I need to tip if there is a service charge?',
             'A mandatory service charge is not a tip under federal law. The business decides how it is shared with staff. You are not expected to add a full tip on top, though you can leave something extra if you want it to go to your server.'),
            ('What is the easiest way to figure out a tip?',
             'Move the decimal point one place left to get 10%, then double it for 20%. For 15%, add half of the 10% amount. On $64.80, 10% is $6.48, 20% is $12.96 and 15% is $9.72.'),
            ('How much do tipped workers earn before tips?',
             'Under federal law, employers can pay tipped employees a cash wage of $2.13 an hour if tips bring them to at least the $7.25 minimum wage. Many states require a higher cash wage.'),
        ],
    },
}
