"""Builds flexrate-rebuild-plan.html. Edit the content here, then run: python3 build.py"""
import pathlib

def a(url, text): return f'<a href="{url}">{text}</a>'
def table(head, rows, cls=''):
    h = ''.join(f'<th>{x}</th>' for x in head)
    b = ''.join('<tr>' + ''.join(f'<td>{c}</td>' for c in r) + '</tr>' for r in rows)
    return f'<div class="scroll {cls}"><table><thead><tr>{h}</tr></thead><tbody>{b}</tbody></table></div>'
def section(i, title, body): return f'<section id="{i}"><h2>{title}</h2>{body}</section>'

S_YELP='https://www.yelp.com/biz/flex-rate-cars-las-vegas'
S_SITE='https://www.flexratecars.com/'
S_UBER='https://earn.uber.com/city/las-vegas-US/15/rentals_category'
S_HERTZ='https://earn.uber.com/en-US/offer/h0jfnn2czsex79gz1k59y7zyv8'
S_SALLY='https://www.drivesally.com/lv'
S_RTO='https://earn.uber.com/haw/offer/e4nnkqz3gdc0d8dfwybda31fqm'
S_DT='https://buyherepayhere.autotrader.com/dealers/Las_Vegas-Nevada-89102/drivetime-west-las-vegas'
S_CARV='https://www.nerdwallet.com/auto-loans/reviews/carvana-used-car-financing'
S_CARV7='https://motor1.com/features/809204/how-carvana-7-day-return-works/'
S_FLEXC='https://www.flexcar.com/blog/flexcar-launches-in-california-as-company-surpasses-300-million-miles-driven'
S_FLEXP='https://www.valuepenguin.com/flexcar-review'
S_SUB='https://usedcarnews.com/auto-econ-news/the-subprime-auto-market-in-2026-why-7-delinquency-matters'
S_WOLF='https://wolfstreet.com/2026/05/19/auto-loan-balances-debt-to-income-ratio-and-delinquencies-of-subprime-prime-auto-loans-in-q1-2026-how-bad-is-it/'
S_LV='https://www.lasvegasnevada.gov/News/Blog/Detail/spanish-speaker-survey-results'
S_FTC='https://www.ftc.gov/business-guidance/resources/automobile-dealers-ftcs-safeguards-rule-frequently-asked-questions'
S_NRS='https://www.leg.state.nv.us/NRS/NRS-482.html'
S_REGZ='https://www.ecfr.gov/current/title-12/chapter-X/part-1026/subpart-C/section-1026.24'
S_APPLE='https://developer.apple.com/app-store/review/guidelines/'

parts=[]

parts.append(section('verdict','The short answer', f'''
<p>FlexRate Cars is a small independent used car dealer at 4625 Wynn Road, Las Vegas. It sells cars, trucks and SUVs, arranges financing for good, bad or no credit, sources cars on request and offers delivery across the US ({a(S_SITE,"website")}). Its Yelp description also says it rents cars weekly and monthly ({a(S_YELP,"Yelp")}). The website never mentions renting.</p>
<p>The site looks premium but a buyer cannot learn the two things they care about: <b>what a car costs</b> and <b>what they would pay each month</b>. I found no price on any of the 23 vehicle pages.</p>
<div class="calls">
 <div><span>Do first</span><p>Protect applicant data. The public finance form asks for SSN and driver licence number, and the Terms and Privacy links lead nowhere.</p></div>
 <div><span>Position</span><p>The Las Vegas dealer that shows the whole price before you visit, in English and Spanish.</p></div>
 <div><span>Build</span><p>A Flutter app for browsing, budget fit, booking and after-sale support. Add weekly rentals once the licence and insurance are confirmed.</p></div>
 <div><span>Rename</span><p>Move to a distinct name. My pick is <b>Sunlane</b>, pending a trademark search. Do not ship as "Flexcar".</p></div>
</div>'''))

parts.append(section('company','What the company is today', table(['Item','What I found','Source'],[
 ['Business','Independent used car dealership. Sales, financing enquiries, trade-ins, vehicle sourcing, nationwide delivery.',a(S_SITE,'Site')],
 ['Rentals','Owner description lists weekly and monthly rentals. Yelp categories: Used Car Dealers, Car Rental. No rates published.',a(S_YELP,'Yelp')],
 ['Location','4625 (S) Wynn Rd, Las Vegas, NV 89103. Serves Las Vegas, Henderson, North Las Vegas.',a(S_SITE,'Site')],
 ['Inventory','23 vehicle pages, model years 2010 to 2024: pickups (Ram, F-150), Mustangs, a Corvette, a Tesla Model X, Audi, BMW, Nissan, Dodge, GMC. Some may be sold; I could not tell.',a(S_SITE,'Site')],
 ['Promises','7-day return on select cars, extended warranty options, inspection before sale.',a(S_SITE+'about','About')],
 ['Proof','Six customer handover stories, including buyers from Pahrump, Arizona and Oklahoma.',a(S_SITE+'customer-stories','Stories')],
 ['Reputation','Yelp shows no recommended reviews and 2 "not recommended" ones, which I did not read. I could not get a Google rating.',a(S_YELP,'Yelp')],
 ['Current brand','"FRC" mark with mountains and sun, tagline "The Nevada Drive", navy and bronze with a green apply button.','Logo and stylesheet'],
 ['Channels','Phone (702) 623-7897, Facebook, Instagram, a Gmail address and sales@flexratecars.com.',a(S_SITE,'Site')],
])
+'<p class="note">Not to be confused with '+a(S_FLEXP,'Flexcar')+', a separate and much larger monthly car company. Your repository and app ID currently use that name.</p>'))

parts.append(section('audit','What is broken on the current site', '<p>Checked on 4 December 2026 by reading the public pages and scripts. I did not submit any form.</p>'+table(['Priority','Finding','Fix'],[
 ['<b class="p1">Urgent</b>','The pre-qualify form requires SSN or ITIN and licence number on an ordinary marketing site. The form markup says <code>method="get"</code> with no destination of its own, so it appears to rely on the site builder\'s default handling.','Confirm where submissions are stored and who can read them. Until then, send credit applications only through the lender or CAPS partner portal.'],
 ['<b class="p1">Urgent</b>','Terms, Cookie and Privacy, Return Policy and Warranty footer links are empty placeholders, and /privacy-policy and /terms return 404.','Publish real policies. Dealers that arrange financing have duties under the '+a(S_FTC,'FTC Safeguards Rule')+' and privacy notice rules. App stores also require a privacy policy.'],
 ['High','The address box sends what an applicant types to a public lookup service (photon.komoot.io).','Disclose it or use a contracted address service.'],
 ['High','No prices found on vehicle pages.','Show cash price, fees and a clearly labelled estimate.'],
 ['High','All 23 vehicle pages have blank VIN and stock number. 8 show no mileage.','Make VIN, mileage, price and title status required before a car goes live.'],
 ['High','Hours conflict: the site says 9 AM to 5 PM; Yelp lists roughly noon to 8 PM or later.','Pick the true hours and update every listing.'],
 ['Medium','The finance form has seven steps and asks for employer, residence, references and co-applicant before the buyer sees any number.','Start with three questions and no SSN. Ask for the rest only for a chosen car.'],
 ['Medium','Data errors: the Corvette trim reads "M Sport" (a BMW term); a Versa page lives at a "kia-soul" address; rental-template text ("Available for your dates?") appears on sale pages.','One cleanup pass, then validate at entry.'],
 ['Medium','The home banner shows Toyota vehicles and Toyota and MG badges, with neither in listed stock.','Use photos of real cars on the lot.'],
 ['Low','Business email is a Gmail address; footer credit is misspelled.','Use the domain email everywhere.'],
])
+'<p class="note">What already works and should carry over: real handover photos, plain and careful financing wording, buying guides, online appointment booking, and a mobile quick-action bar.</p>'))

parts.append(section('market','The market', f'''
<ul>
<li><b>Credit-challenged buyers are under strain.</b> Fitch\'s 60-day-plus delinquency rate on securitised subprime auto loans reached about 6.9% in January 2026, a series high, then eased toward 5.7–6.1% by mid-year ({a(S_SUB,"Used Car News")}, {a(S_WOLF,"Wolf Street")}). Buyers need a payment they can keep, and lenders are cautious.</li>
<li><b>Gig drivers rent by the week.</b> Uber\'s Las Vegas marketplace showed offers around $250–290 a week ({a(S_UBER,"Uber")}, {a(S_HERTZ,"Hertz offer")}). Drive Sally advertises from $380 with insurance and maintenance ({a(S_SALLY,"Drive Sally")}). These are listed prices, which change often.</li>
<li><b>Spanish matters.</b> The City of Las Vegas says Latinos are more than a third of residents ({a(S_LV,"city survey post")}). I saw no Spanish version of the FRC site.</li>
<li><b>Out-of-state buyers exist.</b> FRC\'s own stories show it, and the site already offers delivery.</li>
</ul>
<h3>Who to design for</h3>
<p class="note">These are working hypotheses from the site and market. Check them against FRC\'s real sales before building around them.</p>'''
+table(['Buyer','What they need','What the app gives them'],[
 ['<b>Rebuilding credit</b>, needs a car for work','An honest down payment and payment range, no surprise denial at the desk','"Fits my budget" filter, document checklist, a human reply'],
 ['<b>Gig driver</b>','A reliable car this week, insurance clarity, a weekly price','Weekly rental requests, eligibility rules, renewals'],
 ['<b>Truck or work buyer</b>','Cab, bed, diesel, drivetrain, history','Strong filters, full specs, saved searches and alerts'],
 ['<b>Enthusiast</b> (Mustang, Corvette, Tesla)','Many photos, video, condition detail','Walkaround video, remote reserve, delivery quote'],
 ['<b>Existing customer</b>','Registration, where to pay, warranty questions','"My car" tab with documents, due dates and chat'],
])
+'<h3>Competitors</h3>'+table(['Who','What they offer','Where FRC can win'],[
 ['DriveTime (two Las Vegas lots)',f'Says no minimum credit score; hard pull at the dealership ({a(S_DT,"listing")})','Personal service, trucks and enthusiast cars, sourcing on request'],
 ['Carvana',f'Soft-check pre-qualification ({a(S_CARV,"NerdWallet")}) and a 7-day return ({a(S_CARV7,"Motor1")})','See the car today, talk to a person, help for thin credit files'],
 ['Flexcar',f'Monthly car with insurance and maintenance ({a(S_FLEXP,"ValuePenguin")}); expanding, with no Las Vegas market found ({a(S_FLEXC,"Flexcar")})','Local weekly option plus a path to buying'],
 ['Drive Sally, Hertz and others',f'Weekly gig rentals; Drive Sally also lists drive-to-own at $385–415 a week with $1,000 down ({a(S_RTO,"offer")})','Wider choice of cars, one team for rent and buy'],
])))

ideas=[
 ['Publish price, fees and estimated payment on every car','Trust','High','Low','Now'],
 ['Fix data handling, policies and hours','Risk','High','Low','Now'],
 ['Ask every delivered customer for a Google review','Trust','High','Low','Now'],
 ['One inventory source feeding app, site and marketplaces','Operations','High','Medium','App v1'],
 ['Three-question budget fit with no SSN or credit pull','Conversion','High','Medium','App v1'],
 ['Spanish across app, forms and messages','Reach','High','Medium','App v1'],
 ['Lead inbox for staff with response-time target','Operations','High','Medium','App v1'],
 ['Text and push updates: appointment, documents, registration','Service','High','Medium','App v1'],
 ['Saved search and "notify me when it arrives" (feeds sourcing)','Sales','Medium','Low','App v1'],
 ['60-second walkaround video and an inspection report per car','Trust','High','Medium','App v1'],
 ['Trade-in estimate request from photos','Sales','Medium','Low','Later'],
 ['Weekly and monthly rentals with online requests','Revenue','High','High','Phase 2'],
 ['Rental payments credited toward buying (drive-to-own)','Revenue','High','High','Phase 4'],
 ['Out-of-state flow: video call, remote documents, delivery quote and tracking','Revenue','Medium','Medium','Phase 3'],
 ['Referral reward for past buyers (check state rules first)','Growth','Medium','Low','Later'],
 ['Gig driver and small contractor fleet packages','Revenue','Medium','Medium','Phase 2'],
]
parts.append(section('ideas','How to make the company better', '<p>Filter the list by when to do it.</p><div class="chips" id="chips">'+''.join(f'<button type="button" data-f="{x}" aria-pressed="{str(x=="All").lower()}">{x}</button>' for x in ['All','Now','App v1','Phase 2','Phase 3','Phase 4','Later'])+'</div>'
 +table(['Idea','Helps','Impact','Effort','When'],ideas,'ideas')
 +'''<h3>Three ways to drive</h3><div class="ways">
 <div><h4>Buy</h4><p>Today\'s core business, with open pricing and a faster path to a lender decision.</p></div>
 <div><h4>Rent weekly</h4><p>Already described on Yelp. Make it a real product with rates, deposit, insurance and mileage written down.</p></div>
 <div><h4>Drive to own</h4><p>A later option where some rent counts toward purchase. It carries leasing, lending and consumer protection questions, so a lawyer designs it first.</p></div></div>
<h3>Would weekly rentals pay?</h3><p>Move the sliders. The rate range comes from the listings above. <b>Every cost is my placeholder</b>; replace it with FRC\'s own numbers.</p>
<div class="calc">
 <label for="rate">Weekly rate <output id="o-rate"></output><input id="rate" type="range" min="200" max="450" step="10" value="300"></label>
 <label for="use">Weeks rented per year <output id="o-use"></output><input id="use" type="range" min="10" max="50" step="1" value="38"></label>
 <label for="cost">Insurance, upkeep, fees per week of the year <output id="o-cost"></output><input id="cost" type="range" min="50" max="250" step="5" value="130"></label>
 <label for="car">Cost of the car <output id="o-car"></output><input id="car" type="range" min="6000" max="30000" step="500" value="13000"></label>
 <div class="result"><div><span>Cash left per car per year</span><b id="o-net"></b></div><div><span>Years to recover the car</span><b id="o-pay"></b></div></div>
 <p class="note">Leaves out tax, resale value, damage beyond upkeep, unpaid rent and cost of money.</p>
</div>'''))

parts.append(section('brand','Rebrand', '''
<p>"Flex Rate Cars" is long, sounds like a loan product, shortens to the forgettable "FRC", and sits close to Flexcar. Domain results below are from the .com registry on 4 December 2026. <b>I have not done a USPTO or Nevada trademark search</b>, and one is required before choosing.</p>'''
+table(['Route','Idea','Domain not registered','Trade-off'],[
 ['<b>Sunlane</b> (recommended)','Desert sun plus a clear lane forward. Easy to say in English and Spanish.','drivesunlane.com, sunlaneauto.com','sunlane.com is taken. A quick web search found no US car business by this name.'],
 ['<b>Vello</b>','Short, app-like, no geography.','vellocars.com, drivevello.com','Means little on its own and costs more to teach.'],
 ['<b>Mojave Drive</b>','Strongly Nevada.','drivemojave.com','Common place name, likely hard to protect. Limits expansion.'],
 ['<b>The Nevada Drive</b>','Promotes the existing tagline. Cheapest change.','thenevadadrive.com','Descriptive, and nevadadrive.com is taken.'],
])
+'''<h3>Sunlane direction</h3>
<div class="board">
 <div class="lock"><svg viewBox="0 0 64 64" width="64" height="64" aria-hidden="true"><rect width="64" height="64" rx="14" fill="#102A38"/><path d="M13 33a19 19 0 0 1 38 0z" fill="#FFC53D"/><path d="M27 38 10 56M37 38l17 18" stroke="#F3F6F5" stroke-width="4" stroke-linecap="round"/><path d="M32 40v4M32 50v7" stroke="#FFC53D" stroke-width="4" stroke-linecap="round"/></svg><b>sunlane</b><small>Know the price. Then drive.</small></div>
 <div class="sw"><i style="background:#102A38"></i><span>Night road #102A38</span><i style="background:#FFC53D"></i><span>Lane yellow #FFC53D</span><i style="background:#1F7A6D"></i><span>Go teal #1F7A6D</span><i style="background:#F3F6F5"></i><span>Daylight #F3F6F5</span></div>
</div>
<p><b>Type:</b> Bricolage Grotesque for headlines and prices, Figtree for everything else.<br><b>Voice:</b> plain, specific, respectful of people with rough credit. Say "Estimated $340 a month, with these assumptions". Never "everyone approved".<br><b>Signature element:</b> a price tag on every car that lists the price, fees, down payment and estimate in one block.<br><b>Taglines to test:</b> "Know the price. Then drive." · "Your lane, your payment." · "Claro desde el principio."</p>'''))

def phone(label, body, tab):
    tabs=''.join(f'<span class="{"on" if t==tab else ""}">{t}</span>' for t in ['Cars','Saved','Budget','Visit','My car'])
    return f'<figure><div class="phone"><div class="screen">{body}</div><div class="tabs">{tabs}</div></div><figcaption>{label}</figcaption></figure>'
car='<svg viewBox="0 0 200 80" class="car" aria-hidden="true"><path d="M14 58c0-12 6-16 22-18l24-18c4-3 9-4 16-4h40c10 0 16 3 24 12l8 9c26 3 38 8 38 19v6H14z" fill="currentColor"/><circle cx="52" cy="64" r="13" fill="#0b1c26" stroke="#cfd8db" stroke-width="4"/><circle cx="148" cy="64" r="13" fill="#0b1c26" stroke="#cfd8db" stroke-width="4"/></svg>'
p1=f'<div class="top"><b>sunlane</b><em>EN · ES</em></div><h5>Cars that fit<br>$400 a month</h5><div class="pills"><i class="on">Fits me</i><i>Trucks</i><i>SUVs</i><i>Sedans</i></div><div class="card"><div class="ph">{car}</div><b>2020 Nissan Versa SV</b><small>116k mi · Automatic · FWD</small><div class="row"><strong>$9,900</strong><em>est. $229/mo</em></div></div><div class="card"><div class="ph">{car}</div><b>2018 Nissan Altima 2.5 SV</b><small>116k mi · Automatic · FWD</small><div class="row"><strong>$10,500</strong><em>est. $245/mo</em></div></div>'
p2=f'<div class="top"><span>‹ Cars</span><em>♡ Save</em></div><div class="ph big">{car}</div><b class="h">2018 Tesla Model X 75D</b><small>26,000 mi · AWD · Black · 1 owner</small><div class="tag"><div><span>Cash price</span><span>$31,900</span></div><div><span>Dealer fees</span><span>$499</span></div><div><span>Tax and registration</span><span>est. $3,100</span></div><div><span>Your down payment</span><span>−$4,000</span></div><div class="tot"><span>Estimated monthly</span><span>$733</span></div><small>60 months at an assumed 14% APR. Not an offer of credit.</small></div><div class="btn">Book a test drive</div><div class="btn ghost">Ask about this car</div>'
p3='<div class="top"><span>Budget fit</span><em>1 min</em></div><h5>What feels<br>comfortable?</h5><label>Monthly payment</label><div class="field">$400</div><label>Cash for down payment</label><div class="field">$1,500</div><label>Credit right now</label><div class="pills"><i>Good</i><i>Fair</i><i class="on">Rebuilding</i><i>None yet</i></div><div class="info">No SSN. No credit check. This only sorts cars.</div><div class="btn">Show 6 cars that may fit</div><small class="c">A lender decides approval and terms.</small>'
p4='<div class="top"><span>Book a visit</span><em>Step 1 of 2</em></div><h5>2018 Tesla<br>Model X</h5><div class="pills"><i class="on">Test drive</i><i>Video call</i><i>Phone</i></div><label>Day</label><div class="days"><i>Mon<b>7</b></i><i class="on">Tue<b>8</b></i><i>Wed<b>9</b></i><i>Thu<b>10</b></i></div><label>Time, Las Vegas</label><div class="pills"><i>12:30</i><i class="on">2:00</i><i>3:30</i><i>5:00</i></div><div class="info">4625 Wynn Rd · Bring your licence.</div><div class="btn">Continue</div>'
p5='<div class="top"><span>My car</span><em>Chat</em></div><b class="h">2019 Dodge Charger R/T</b><small>Bought at the Wynn Road lot</small><div class="steps"><div class="done">Paperwork signed</div><div class="done">Temporary tag issued</div><div class="now">Registration in progress<small>We will message you when plates are ready.</small></div><div>First service reminder</div></div><div class="card flat"><b>Where to pay</b><small>Your lender, due the 15th. Tap for details.</small></div><div class="card flat"><b>Documents</b><small>Bill of sale · Warranty · Buyers Guide</small></div><div class="btn ghost">Message the team</div>'
parts.append(section('app','The mobile app', '''<p>One promise: <b>find a car you can actually afford, see the whole price, and get a person fast.</b> Buying happens in person or with the lender. The app gets people there and keeps helping after.</p>'''
+'<div class="phones">'+phone('Home: sorted by what fits',p1,'Cars')+phone('Car page with the price tag',p2,'Cars')+phone('Budget fit without SSN',p3,'Budget')+phone('Booking',p4,'Visit')+phone('After the sale',p5,'My car')+'</div>'
+'<p class="note">Concept screens. All prices, fees, payments, dates, steps and due dates are invented samples, not FRC data. Sample payments assume $499 fees, about $1,000 tax and registration on the sedans, $1,500 down, 60 months at 14% APR. Car drawings stand in for real photos.</p>'
+'<h3>First release</h3>'+table(['In version 1','Held back'],[
 ['Inventory with filters, search and saved cars','Credit application with SSN inside the app'],
 ['Car page: photos, video, specs, VIN, price tag','In-app loan or rent payments'],
 ['Budget fit (no credit pull)','Weekly rental booking'],
 ['Visit, test drive and call booking','Drive-to-own'],
 ['Request a car FRC does not have, with alerts','Instant trade-in valuation'],
 ['English and Spanish, push messages, tap to call or text','Remote signing and delivery tracking'],
 ['Staff screen: add cars, answer leads, manage visits','Full dealer management system'],
])
+'<p>The "My car" tab can start small in version 1 as documents, status and chat. FRC\'s own Jimmy story, about registration and payment help a month after purchase, shows the need.</p>'
+'<h3>How to build it</h3>'+table(['Layer','Choice'],[
 ['App','Flutter, one codebase for iOS and Android (already set up and running on both)'],
 ['Backend','Supabase: Postgres, sign-in, photo storage, row-level security, server functions'],
 ['Staff tools','Start as a simple web admin on the same backend'],
 ['Booking','The site already books through a Cloudflare Worker. Ask who owns it, then reuse or replace it.'],
 ['Credit','Link out to the lender or CAPS partner portal. The app stores no SSN.'],
 ['Inventory','VIN decoding to fill specs, and required fields before publishing'],
 ['Website later','New site reads the same inventory. Choose the web framework then; it needs to rank in search.'],
])
+'<h3>Core data</h3><p><code>vehicle</code> · <code>vehicle_media</code> · <code>lead</code> · <code>appointment</code> · <code>saved_search</code> · <code>customer</code> · <code>ownership</code> · <code>document</code> · <code>message</code> · <code>staff_user</code>. Rentals later add <code>rental_rate</code>, <code>rental</code> and <code>inspection</code>.</p>'))

parts.append(section('rules','Rules to clear before launch', '<p>This is a checklist for a Nevada attorney, not legal advice.</p>'+table(['Area','Why it matters'],[
 ['Short-term rentals',f'Nevada requires a short-term lessor licence for rentals of 31 days or less ({a(S_NRS,"NRS 482")}). Confirm FRC holds one, plus rental insurance and local taxes.'],
 ['Customer financial data',f'Written security program under the {a(S_FTC,"Safeguards Rule")}.'],
 ['Advertising payments',f'Showing a payment or down payment can require further credit disclosures ({a(S_REGZ,"Regulation Z, 1026.24")}). Review the price tag design.'],
 ['Credit decisions','Fair lending rules apply, including notices when credit is denied. "Budget fit" must not act as an approval filter.'],
 ['Texting','Get recorded consent before marketing texts.'],
 ['App stores',f'Privacy policy, data disclosures and account deletion if accounts exist. Loan features face extra {a(S_APPLE,"Apple rules")}.'],
])))

parts.append(section('plan','Roadmap', '<p>Durations are my estimates for one developer working with AI tools. They move with the owner\'s speed on content and legal answers.</p><ol class="road">'
+''.join(f'<li><span>{w}</span><div><h4>{t}</h4><p>{d}</p></div></li>' for w,t,d in [
 ('Week 1','Fix the risks','Data handling, policies, hours, listing errors, prices on cars. Pitch the owner.'),
 ('Weeks 2–3','Decide the brand','Trademark search, name, logo, app design in Figma, five buyer conversations.'),
 ('Weeks 4–9','Build app version 1','Backend and staff admin, inventory, car page, budget fit, booking, Spanish.'),
 ('Weeks 10–11','Beta and store review','TestFlight and Play testing with staff and past customers, then release.'),
 ('Phase 2','Rentals','Only after licence, insurance and rates are confirmed.'),
 ('Phase 3','New website','Same brand and inventory, local search pages, redirects from the old domain.'),
 ('Phase 4','Drive to own','Legal design, then a small pilot.'),
])+'</ol><h3>How we will know it works</h3>'+table(['Measure','Starting target (to adjust after a baseline)'],[
 ['Cars with price, VIN, mileage and 10+ photos','100%'],['First reply to a new lead','Under 10 minutes in open hours'],['Booked visits that show up','60% or more'],['Delivered customers leaving a review','1 in 3'],['Leads from the app and site','Measure the current month first'],
])))

parts.append(section('ask','Questions for the owner', '''<ol>
<li>Are you the owner, or building this as a pitch? Who approves the name and budget?</li>
<li>Do you rent cars today? How many, at what rate, under which licence and insurance?</li>
<li>How many cars do you sell a month, and where do buyers come from?</li>
<li>How do you finance: outside lenders, CAPS, or your own payments?</li>
<li>Where do website credit applications go, and who can see them?</li>
<li>What system holds inventory now? Can it export?</li>
<li>What are the real hours?</li>
<li>How attached are you to the FRC name and mountain logo?</li>
<li>How much of the business speaks Spanish, among staff and buyers?</li>
</ol>'''))

parts.append(section('limits','What I could not verify','''<ul>
<li>No Google rating, sales volume, revenue, staff size or founding date.</li>
<li>CarGurus and Yahoo listings refused access.</li>
<li>Where the finance form actually sends data, because I did not submit it.</li>
<li>Whether FRC holds a rental licence, or how many listed cars are still available.</li>
<li>Competitor prices come from their own listings and third-party pages.</li>
<li>Trademark availability for every proposed name.</li>
</ul>'''))

nav=''.join(f'<a href="#{i}">{t}</a>' for i,t in [('verdict','Answer'),('company','Company'),('audit','Site audit'),('market','Market'),('ideas','Ideas'),('brand','Rebrand'),('app','App'),('rules','Rules'),('plan','Roadmap'),('ask','Questions')])

CSS='''
/* one reading column; app screens and brand board break wider */
:root{--bg:#f3f6f5;--card:#fff;--fg:#102a38;--mute:#51666f;--line:#d6dfde;--accent:#1f7a6d;--sun:#ffc53d;--bad:#b3362b;--d:"Bricolage Grotesque",system-ui,sans-serif;--b:"Figtree",system-ui,sans-serif}
@media (prefers-color-scheme:dark){:root:not([data-theme="light"]){--bg:#0b1b24;--card:#122833;--fg:#e8f0ef;--mute:#9db1b7;--line:#274250;--accent:#6fd0bf;--bad:#ff958a;color-scheme:dark}}
:root[data-theme="dark"]{--bg:#0b1b24;--card:#122833;--fg:#e8f0ef;--mute:#9db1b7;--line:#274250;--accent:#6fd0bf;--bad:#ff958a;color-scheme:dark}
*{box-sizing:border-box}html{scroll-behavior:smooth}body{background:var(--bg);color:var(--fg);font:16px/1.6 var(--b);margin:0}
.wrap{max-width:1080px;margin:auto;padding-block:40px 80px;padding-left:max(16px,env(safe-area-inset-left,0px));padding-right:max(16px,env(safe-area-inset-right,0px))}
h1,h2,h3,h4,h5{font-family:var(--d);line-height:1.15;text-wrap:balance;margin:0}
h1{font-size:clamp(34px,6vw,62px);letter-spacing:-.02em;max-width:16ch}h2{font-size:30px;margin-bottom:16px}h3{font-size:20px;margin:32px 0 10px}h4{font-size:17px}
header p{color:var(--mute);max-width:62ch}.lane{height:6px;margin:24px 0;background:repeating-linear-gradient(90deg,var(--sun) 0 44px,transparent 44px 68px)}
nav{display:flex;flex-wrap:wrap;gap:6px 18px;font-weight:600;font-size:14px}a{color:var(--accent);text-underline-offset:3px}
section{padding-top:56px;scroll-margin-top:12px}p,ul,ol{max-width:72ch}li{margin-bottom:6px}.note{color:var(--mute);font-size:14px}
code{font-size:.87em;background:var(--card);border:1px solid var(--line);border-radius:4px;padding:0 4px;overflow-wrap:anywhere}
.scroll{overflow-x:auto;background:var(--card);border:1px solid var(--line);border-radius:10px;margin:12px 0}
table{border-collapse:collapse;width:100%;font-size:14.5px;min-width:520px}th,td{text-align:left;vertical-align:top;padding:11px 14px;border-bottom:1px solid var(--line)}tr:last-child td{border:0}th{font-size:12px;text-transform:uppercase;letter-spacing:.07em;color:var(--mute)}
.p1{color:var(--bad)}
.calls,.ways{display:grid;gap:14px;grid-template-columns:repeat(auto-fit,minmax(220px,1fr));margin-top:20px}.ways{grid-template-columns:repeat(auto-fit,minmax(250px,1fr))}
.calls>div,.ways>div{background:var(--card);border:1px solid var(--line);border-top:5px solid var(--sun);padding:16px;border-radius:4px 4px 10px 10px}.calls span{font:700 20px var(--d)}.calls p,.ways p{margin:8px 0 0;font-size:14.5px}
.chips{display:flex;flex-wrap:wrap;gap:8px}.chips button{font:600 13px var(--b);padding:6px 14px;border-radius:99px;border:1px solid var(--line);background:var(--card);color:var(--fg);cursor:pointer}.chips button[aria-pressed="true"]{background:var(--sun);border-color:var(--sun);color:#102a38}
:focus-visible{outline:3px solid var(--accent);outline-offset:2px}
.calc{background:var(--card);border:1px solid var(--line);border-radius:10px;padding:18px;display:grid;gap:16px;grid-template-columns:repeat(auto-fit,minmax(240px,1fr))}.calc label{font-size:14px;display:block}.calc output{float:right;font-weight:700;font-variant-numeric:tabular-nums}.calc input{width:100%;accent-color:var(--accent)}.calc .result,.calc>p{grid-column:1/-1;margin:0}.result{display:flex;flex-wrap:wrap;gap:36px}.result span{display:block;font-size:13px;color:var(--mute)}.result b{font:700 34px var(--d);font-variant-numeric:tabular-nums}
.board{display:grid;grid-template-columns:repeat(auto-fit,minmax(260px,1fr));gap:14px}.lock{background:#102a38;color:#f3f6f5;border-radius:12px;padding:28px;display:grid;justify-items:start;gap:6px;border:1px solid var(--line)}.lock b{font:800 44px var(--d);letter-spacing:-.03em}.lock small{color:#ffc53d;font-size:15px}.lock svg{border:1px solid #2d4d5e;border-radius:14px}
.sw{display:grid;grid-template-columns:56px 1fr;gap:10px;align-items:center;background:var(--card);border:1px solid var(--line);border-radius:12px;padding:20px;font-size:14px}.sw i{height:36px;border-radius:7px;border:1px solid var(--line)}
.phones{display:flex;flex-wrap:wrap;gap:28px 22px;justify-content:center;margin-top:22px}figure{margin:0;width:280px;max-width:100%}figcaption{text-align:center;font-size:13.5px;font-weight:600;margin-top:10px}
.phone{height:580px;border:8px solid #06121a;outline:1px solid var(--line);border-radius:38px;background:#f3f6f5;color:#102a38;display:flex;flex-direction:column;overflow:hidden;font-size:12px;line-height:1.35}
.screen{flex:1;padding:18px 14px 8px;display:flex;flex-direction:column;gap:8px;min-height:0}.top{display:flex;justify-content:space-between;font-weight:700}.top b{font:800 17px var(--d)}.top em{font-style:normal;color:#1f7a6d}
.screen h5{font-size:22px;margin-top:4px}.screen small{color:#51666f;display:block;font-size:11px}.screen .h{font:700 17px var(--d)}.screen label{font-weight:700;margin-top:4px}
.pills{display:flex;flex-wrap:wrap;gap:5px}.pills i,.days i{font-style:normal;background:#fff;border:1px solid #d6dfde;border-radius:99px;padding:5px 10px;font-weight:600}.pills i.on,.days i.on{background:#102a38;border-color:#102a38;color:#fff}.days{display:grid;grid-template-columns:repeat(4,1fr);gap:6px}.days i{border-radius:10px;text-align:center}.days b{display:block;font-size:16px}
.card{background:#fff;border-radius:12px;padding:9px 10px;border:1px solid #d6dfde}.card.flat{padding:10px}.ph{height:72px;background:linear-gradient(180deg,#ffe3a1,#f6f0df 70%,#c9d4d3 70%);border-radius:8px;display:grid;place-items:end center;margin-bottom:6px;color:#1f4a5c}.ph.big{height:118px;margin:0}.car{width:70%;max-height:90%}
.row{display:flex;justify-content:space-between;align-items:baseline;margin-top:3px}.row strong{font:800 16px var(--d)}.row em{font-style:normal;color:#1f7a6d;font-weight:700}
.tag{background:#fff;border:2px solid #102a38;border-top:8px solid #ffc53d;border-radius:8px;padding:8px 10px;font-variant-numeric:tabular-nums}.tag div{display:flex;justify-content:space-between;padding:2.5px 0}.tag .tot{border-top:2px dashed #102a38;margin-top:4px;padding-top:6px;font:800 14px var(--d)}
.btn{background:#1f7a6d;color:#fff;text-align:center;font-weight:700;border-radius:10px;padding:9px}.btn.ghost{background:transparent;color:#102a38;border:1.5px solid #102a38}.field{background:#fff;border:1px solid #b9c8c7;border-radius:10px;padding:9px 12px;font:700 18px var(--d)}.info{background:#e0efec;border-radius:10px;padding:10px}.c{text-align:center}
.steps div{border-left:3px solid #c9d4d3;padding:5px 0 7px 12px;font-weight:600}.steps .done{border-color:#1f7a6d}.steps .now{border-color:#ffc53d}
.tabs{display:flex;justify-content:space-around;background:#fff;border-top:1px solid #d6dfde;padding:10px 4px 14px;font-size:10.5px;font-weight:600;color:#6a7d85}.tabs .on{color:#102a38;box-shadow:0 -3px 0 #ffc53d}
.road{list-style:none;padding:0;max-width:none}.road li{display:grid;grid-template-columns:120px 1fr;gap:16px;padding:14px 0;border-bottom:1px solid var(--line);margin:0}.road span{font-weight:700;color:var(--accent)}.road p{margin:4px 0 0}
@media(max-width:520px){.road li{grid-template-columns:1fr;gap:4px}}
@media (prefers-reduced-motion:reduce){html{scroll-behavior:auto}}
'''
JS='''
const $=i=>document.getElementById(i), usd=n=>(n<0?'−$':'$')+Math.abs(Math.round(n)).toLocaleString('en-US');
function calc(){const r=+$('rate').value,u=+$('use').value,c=+$('cost').value,k=+$('car').value,net=r*u-c*52;
$('o-rate').textContent=usd(r);$('o-use').textContent=u;$('o-cost').textContent=usd(c);$('o-car').textContent=usd(k);
$('o-net').textContent=usd(net);$('o-pay').textContent=net>0?(k/net).toFixed(1):'Never';}
['rate','use','cost','car'].forEach(i=>$(i).addEventListener('input',calc));calc();
$('chips').addEventListener('click',e=>{const b=e.target.closest('button');if(!b)return;
$('chips').querySelectorAll('button').forEach(x=>x.setAttribute('aria-pressed',x===b));
document.querySelectorAll('.ideas tbody tr').forEach(t=>t.hidden=b.dataset.f!=='All'&&t.lastElementChild.textContent!==b.dataset.f);});
'''
html=f'''<title>FlexRate Rebuild Plan</title>
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Bricolage+Grotesque:opsz,wght@12..96,600;12..96,800&family=Figtree:wght@400;600;700&display=swap">
<style>{CSS}</style>
<div class="wrap"><header><h1>Rebuilding FlexRate Cars, app first</h1><p>Company study, site audit, market, ideas, rebrand and mobile app concept for review. Researched 4 December 2026.</p><div class="lane"></div><nav>{nav}</nav></header>
{''.join(parts)}</div><script>{JS}</script>'''
pathlib.Path(__file__).with_name('flexrate-rebuild-plan.html').write_text(html)
print(len(html))
