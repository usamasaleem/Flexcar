"""Builds sunlane-studio-exploration.html. Edit here, then run: python3 build_studio.py
Reuses the stylesheet in build.py."""
import pathlib, re
here = pathlib.Path(__file__).parent
CSS = re.search(r"CSS='''(.*?)'''", (here/'build.py').read_text(), re.S).group(1)

def a(u,t): return f'<a href="{u}">{t}</a>'
def table(head, rows, cls=''):
    return f'<div class="scroll {cls}"><table><thead><tr>'+''.join(f'<th>{x}</th>' for x in head)+'</tr></thead><tbody>'+''.join('<tr>'+''.join(f'<td>{c}</td>' for c in r)+'</tr>' for r in rows)+'</tbody></table></div>'
def cards(items): return '<div class="ways">'+''.join(f'<div><h4>{t}</h4><p>{d}</p></div>' for t,d in items)+'</div>'

STORE='https://apps.apple.com/us/app/cropy-ai-car-photo-studio/id6452469840'
SITE='https://cropy.ai/'; PRICE='https://cropy.ai/pricing'; FAQ='https://cropy.ai/faq'
HD='https://heydreaming.com/blog/best-ai-photo-editing-software-car-dealerships-2026'
SPY='https://www.spyne.ai/pricing'
PR='https://www.photoroom.com/api/pricing'
GEM='https://ai.google.dev/gemini-api/docs/pricing'
FB='https://autobook.io/blog/facebook-ai-info-label-car-photos'
FBD='https://www.dealervlo.com/blog/facebook-marketplace-posting-tools-for-dealers'
EU='https://www.weber-media.com/en/insights/eu-ai-act-car-dealers-ai-images'
FORUM='https://forum.dealerrefresh.com/threads/ai-image-generating-tools.11154/'
APPLE='https://developer.apple.com/app-store/review/guidelines/'
SBP='https://developer.apple.com/app-store/small-business-program/'

S=[]
def sec(i,nav,title,body): S.append((i,nav,f'<section id="{i}"><h2>{title}</h2>{body}</section>'))

sec('answer','Answer','The short answer', '''
<p>Build a paid car photo app, working name <b>Sunlane Studio</b>, as a sub-app of the FlexRate Cars rebrand. Matching Cropy's background swap is the entry ticket and several tools already do it cheaply. Win on five things around it:</p>'''
+cards([('Proof the car was not changed','Only the surroundings are edited. Every export can show the original beside it.'),
('A finished listing, not just photos','Scan the VIN, shoot the car, get photos, specs, English and Spanish text, a price card and a short video.'),
('Works on a real lot','Capture offline, check quality on the phone, upload later, never charge for a failed result.'),
('Posts ready to publish','Turn a finished photo into a branded poster and send it to Instagram, Facebook or a marketplace.'),
('Billing people trust','Clear plans, one-off packs, unused credits roll over, cancel inside the app.')])
+'<p class="note">I read "flash car rate" as FlexRate Cars and "drop / crappy" as Cropy. This studio app is separate from the car buyer app in the first plan. Both can share a backend.</p>')

sec('cropy','Cropy','How Cropy works', table(['Item','Finding','Source'],[
['Company','Cropy AI, Inc. App released August 2023; version 2.2.14 updated 1 December 2026.',a(STORE,'App Store')],
['Rating','4.8 from 425 US ratings. Its website states 4.6.',a(STORE,'App Store')+', '+a(SITE,'site')],
['Reach (its claim)','1,500+ dealers on the website; "thousands" in 50+ countries in the app listing.',a(SITE,'Site')],
['Platforms','iPhone, Android and web. API on request. No team roles or seats described.',a(FAQ,'FAQ')],
['Flow','Upload or shoot with a silhouette guide, pick a 3D studio, add plate and wall logo, process.',a(STORE,'Listing')],
['Features','Background swap with floor reflection and shadow, weekly new studios, custom showrooms, plate designer, wall logo, interior window cleanup, image enhancement, angle correction, 4x upscale, 360 spin from video, API.',a(SITE,'Site')+', '+a(FAQ,'FAQ')],
['Free use','5 credits, no card. One credit per photo.',a(FAQ,'FAQ')],
['US in-app prices','50 credits $24.99 ($0.50 each), 100 for $39.99 ($0.40), 300 for $99.99 ($0.33).',a(STORE,'App Store')],
['Web plans','Did not load on Cropy\'s pricing page. A rival reports $21.99 a month for 50, up to $149.99 for 500.',a(PRICE,'Pricing')+', '+a(HD,'rival article')],
['Refunds','Used credits are not refunded; renewals are not refunded; cancelling goes through support.',a(FAQ,'FAQ')],
['Marketing claim','"Up to 83% more clicks" in the app listing; the website also says 62%. I found no evidence for either.',a(STORE,'Listing')+', '+a(SITE,'site')],
['Languages','9 in the app, including Spanish.',a(STORE,'App Store')],
])
+'<h3>Where users complain</h3><p>The rating is strong. I found only about a dozen recent written reviews across the stores I checked, so treat these as leads to test.</p>'
+table(['Complaint seen','Our answer'],[
['Hard to cancel, or charged without using it','Store-managed subscription, cancel in two taps, reminder before renewal'],
['Processing never finished; background change did not work','Visible queue, retry, automatic credit return'],
['A logo on the photo could not be removed','Every overlay is an editable layer until export'],
['Wants to buy credits without subscribing','Packs and plans side by side'],
['Output carried an "AI" note','Say up front what gets labelled and why'],
['Having to create an account is annoying','Try the first car as a guest'],
['Price is unclear','Prices visible before sign-up'],
]))

sec('rivals','Rivals','The wider field', table(['Tool','What stands out','Published price'],[
['Cropy','3D studios, plate designer, simple flow','$0.33–0.50 per photo (US in-app)'],
['Spyne','Capture with offline support, web console, inventory system integrations, tours and descriptions ('+a(SPY,'Spyne')+')','Sales quote'],
['CarCutter','Photos, 360 and video; many inventory system links*','Quote*'],
['Car Background AI','Self-serve with API on every plan*','$29 for 75, $119 for 400 a month*'],
['AutoBG','Pay as you go, image API*','50 credits $32.50*'],
['MotorCut','Mobile app, branding, API*','From $50 for 80 credits*'],
['HeyDreaming','Web only, very cheap*','$9.99 for 100 a month'],
])+'<p class="note">* Taken from '+a(HD,'an article by HeyDreaming')+', which sells a competing tool. Not verified. The App Store also lists autofox.ai, Car Studio AI, Glo3D, Optifo, Drivee and others.</p><p><b>What this means:</b> a plain background changer is a crowded, falling-price product. Capture guidance, offline use, 360 and integrations already exist somewhere. Our edge has to be the combination, done well for small independent dealers.</p>')

M=lambda v:{'y':'<b>Yes</b>','p':'Partly','n':'Not found','1':'<b>Version 1</b>','2':'Version 2','3':'Later'}[v]
sec('gap','Gap','Cropy against our plan', table(['Capability','Cropy today','Sunlane Studio'],[[n,M(c),M(u)] for n,c,u in [
('Studio background with shadow and reflection','y','1'),('Social posters made from the finished photo','n','1'),('Share to social apps with caption','n','1'),('Direct publish to Instagram and Facebook Page','n','2'),('Scheduling and auto-posts for new arrivals','n','3'),('Guided capture silhouettes','y','1'),('Dealer logo and plate cover','y','1'),('Interior window cleanup','y','2'),('Upscale and enhancement','y','2'),('360 spin from video','y','3'),('Custom showroom from your own lot photo','p','2'),
('Original beside edited, car-unchanged check','n','1'),('Offline capture and upload queue','n','1'),('On-phone blur, glare and framing check','n','1'),('VIN scan fills the car record','n','1'),('Listing text in English and Spanish','n','1'),('Failed result returns credit automatically','n','1'),('Team seats, roles, approval','n','2'),('Damage walkaround and condition report','n','2'),('Price and window card, social video','n','2'),('Marketplace and inventory export feeds','p','2'),
]])+'<p class="note">"Not found" means I saw no mention on Cropy\'s listing, site or FAQ. I have not tested the app. Doing that with the five free credits is the next research step.</p>')

feats=[
('Capture','Shot list per body type with silhouettes','1','Low'),('Capture','Live checks: blur, tilt, glare, car cut off, finger over lens','1','Medium'),('Capture','Offline mode with background upload','1','Medium'),('Capture','Level and distance guide; voice prompts for hands-free walkaround','2','Medium'),('Capture','Record one walkaround video and pull the best frames','3','High'),
('Editing','Studio backgrounds, matched shadow and reflection','1','High'),('Editing','Batch a whole car with one consistent studio','1','Medium'),('Editing','Logo, banner and plate cover as editable layers','1','Low'),('Editing','Exposure and white balance that leaves paint colour true','1','Medium'),('Editing','Manual brush to fix an edge, free of charge','1','Medium'),('Editing','Interior windows and cluttered interior background','2','High'),('Editing','Your showroom: build a backdrop from photos of your lot','2','High'),('Editing','Reflection clean-up on glass and paint, shown in the proof view','3','High'),
('Trust','Proof view: original beside edited','1','Low'),('Trust','Car-pixel check that blocks results where the car changed','1','High'),('Trust','Disclosure caption and kept originals','1','Low'),('Trust','Damage markers with close-ups, never auto-removed','2','Medium'),('Trust','Shareable verified page per car for buyers','3','Medium'),
('Listing','VIN barcode scan and decode','1','Low'),('Listing','Odometer and tyre photo reading, confirmed by a person','2','Medium'),('Listing','Description in English and Spanish from verified facts only','1','Low'),('Listing','Price card, QR window sticker, buyer flyer','2','Low'),('Listing','15-second video and social posts','2','Medium'),
('Publish','One-tap export in each marketplace\'s size and order','1','Low'),('Publish','Direct push to FlexRate inventory and the buyer app','1','Medium'),('Publish','CSV, FTP and API feeds to inventory systems and ad catalogues','2','High'),
('Team','Guest trial, then dealership account','1','Medium'),('Team','Seats, roles, review and approve','2','Medium'),('Team','Lot board: which cars lack photos, days since listing','2','Low'),('Team','Photographer mode serving several dealers','3','Medium'),
('Social','Poster templates filled from the car record','1','Medium'),('Social','All sizes at once: feed, square, story, link','1','Low'),('Social','Dealer brand kit: logo, colours, phone, handle','1','Low'),('Social','Captions and hashtags in English and Spanish','1','Low'),('Social','Share sheet to Instagram, Facebook, WhatsApp and more','1','Low'),('Social','One-tap publish to Instagram professional and Facebook Page','2','High'),('Social','Carousel: poster first, studio photos after','2','Medium'),('Social','Schedule and content calendar','3','Medium'),('Social','Price drop and Sold posts suggested automatically','3','Medium'),('Social','Short vertical video with captions for Reels and TikTok','3','High'),
('Insight','Photo completeness score per car','2','Low'),('Insight','Lead and view tracking from our share links','3','Medium'),
]
areas=['All','Capture','Editing','Trust','Listing','Social','Publish','Team','Insight']
sec('ideas','Features',f'Feature brainstorm: {len(feats)} ideas','<p>Filter by area. Release 1 is what ships first.</p><div class="chips" id="chips">'+''.join(f'<button type="button" data-f="{x}" aria-pressed="{str(x=="All").lower()}">{x}</button>' for x in areas)+'</div>'+table(['Area','Feature','Release','Build effort'],feats,'ideas')
+'<h3>Bigger bets to test with dealers</h3>'+cards([('Lot to live','Scan VIN at intake, shoot, approve, and the car appears on the website and buyer app minutes later.'),('Arrival and return reports','The same guided walkaround records a car going out on rental and coming back. This ties the studio to weekly rentals.'),('Private seller pass','A one-off purchase for someone selling one car. Test it after dealers.'),('Photo rescue','Upload old listing photos and fix a whole inventory in one batch.')]))

tabs=['Cars','Shoot','Studio','Export','Account']
def phone(label,body,tab): return f'<figure><div class="phone"><div class="screen">{body}</div><div class="tabs">'+''.join(f'<span class="{"on" if t==tab else ""}">{t}</span>' for t in tabs)+f'</div></div><figcaption>{label}</figcaption></figure>'
def car(cls=''): return f'<svg viewBox="0 0 200 80" class="car {cls}" aria-hidden="true"><path d="M14 58c0-12 6-16 22-18l24-18c4-3 9-4 16-4h40c10 0 16 3 24 12l8 9c26 3 38 8 38 19v6H14z"/><circle cx="52" cy="64" r="13"/><circle cx="148" cy="64" r="13"/></svg>'
p1=f'<div class="top"><span>Shoot · 3 of 12</span><em>Offline</em></div><b class="h">Front left corner</b><div class="view">{car("ghost")}</div><div class="info ok">Framing good · Level · Sharp</div><div class="strip"><i class="d">1</i><i class="d">2</i><i class="on">3</i><i>4</i><i>5</i><i>6</i></div><div class="shutter"></div><small class="c">Saved on this phone. Uploads on Wi-Fi.</small>'
p2=f'<div class="top"><span>Studio</span><em>12 photos</em></div><div class="view studio">{car()}</div><label>Backdrop</label><div class="swatches"><i class="s1 on">Daylight</i><i class="s2">Night</i><i class="s3">My lot</i></div><label>Layers</label><div class="line">Wall logo<b>On</b></div><div class="line">Plate cover<b>On</b></div><div class="line">Floor reflection<b>Soft</b></div><div class="btn">Make 12 photos · 12 credits</div>'
p3=f'<div class="top"><span>Proof</span><em>3 / 12</em></div><label>Original</label><div class="view lot">{car()}</div><label>Studio</label><div class="view studio">{car()}</div><div class="info ok"><b>Car unchanged</b><br>Background replaced. Paint, wheels and marks kept.</div><div class="btn">Approve</div><div class="btn ghost">Fix an edge</div>'
p4='<div class="top"><span>Listing pack</span><em>EN · ES</em></div><b class="h">2018 Nissan Altima 2.5 SV</b><small>VIN scanned · specs filled · check before publishing</small><div class="line">12 studio photos<b>Ready</b></div><div class="line">Description, English<b>Ready</b></div><div class="line">Descripción, español<b>Ready</b></div><div class="line">Price card with QR<b>Add price</b></div><div class="line">15 s video<b>Ready</b></div><label>Send to</label><div class="pills"><i class="on">Our website</i><i class="on">Files</i><i>Feed</i><i>Share</i></div><div class="btn">Publish</div>'
p5='<div class="top"><span>Plans</span><em>Restore</em></div><h5>First car was free.</h5><div class="plan"><b>Starter</b><span>$24.99 / mo</span><small>60 photos</small></div><div class="plan on"><b>Dealer</b><span>$79.99 / mo</span><small>300 photos · listing pack</small></div><div class="plan"><b>Pro</b><span>$199.99 / mo</span><small>1,000 photos · team</small></div><div class="plan"><b>One-off pack</b><span>$14.99</span><small>25 photos, no subscription</small></div><div class="btn">Continue</div><small class="c">Renews monthly until cancelled. Cancel in your store settings.</small>'
sec('screens','Screens','App concept','<div class="phones">'+phone('Guided, offline capture',p1,'Shoot')+phone('Studio with editable layers',p2,'Studio')+phone('Proof view',p3,'Studio')+phone('Listing pack',p4,'Export')+phone('Plans',p5,'Account')+'</div><p class="note">Concept screens with drawings in place of photos. Prices are proposals. The car facts are examples.</p>')

META='https://developers.facebook.com/documentation/instagram-platform/content-publishing.md'
FBP='https://developers.facebook.com/documentation/pages-api/posts'
TT='https://vorplabs.com/agent-tools/tiktok-content-posting-api'
GBP='https://developers.google.com/my-business/reference/rpc/google.mybusiness.v4'
EBAY='https://developer.ebay.com/api-docs/user-guides/static/trading-user-guide/ebay-motors-categories.html'
maker=f'''<div class="maker"><div class="controls">
<label for="m-kind">Post type<select id="m-kind"><option>Just arrived</option><option>Price drop</option><option>Sold. Thank you!</option><option>Rent by the week</option></select></label>
<label for="m-style">Style<select id="m-style"><option value="night">Night road</option><option value="sun">Lane yellow</option><option value="day">Daylight</option></select></label>
<label for="m-size">Size<select id="m-size"><option value="4/5">Feed 1080×1350</option><option value="1/1">Square 1080×1080</option><option value="9/16">Story 1080×1920</option><option value="1200/630">Link 1200×630</option></select></label>
<label for="m-car">Car<input id="m-car" value="2018 Nissan Altima 2.5 SV" maxlength="34"></label>
<label for="m-price">Price line<input id="m-price" value="$10,500" maxlength="18"></label>
<label for="m-dealer">Dealer line<input id="m-dealer" value="Your Dealership · Las Vegas" maxlength="34"></label></div>
<div class="stage"><div id="poster" class="poster night" style="aspect-ratio:4/5"><div class="kick" id="v-kind">Just arrived</div><div class="pcar" id="v-car">2018 Nissan Altima 2.5 SV</div><div class="pimg">{car()}</div><div class="pfoot"><b id="v-price">$10,500</b><span id="v-dealer">Your Dealership · Las Vegas</span></div></div></div></div>'''
q1='<div class="top"><span>Make a post</span><em>EN · ES</em></div><div class="mini night"><small>JUST ARRIVED</small><b>2018 Nissan Altima</b>'+car()+'<strong>$10,500</strong></div><label>Template</label><div class="swatches"><i class="on">Arrival</i><i>Price drop</i><i>Sold</i></div><label>Sizes</label><div class="pills"><i class="on">Feed</i><i class="on">Story</i><i>Square</i><i>Link</i></div><div class="btn">Write caption</div>'
q2='<div class="top"><span>Publish</span><em>Preview</em></div><label>Caption</label><div class="card flat">Just arrived: 2018 Nissan Altima 2.5 SV, 116k miles. Come see it in Las Vegas.</div><div class="line">Instagram (business)<b>Connected</b></div><div class="line">Facebook Page<b>Connected</b></div><div class="line">Marketplace<b>Copy and open</b></div><div class="line">WhatsApp, other apps<b>Share</b></div><div class="btn">Post to 2 accounts</div><div class="btn ghost">Save to phone</div><small class="c">You see every post before it goes out.</small>'
sec('social','Posters','From finished photo to published post','''<p>After editing, the app offers <b>Make a post</b>. It fills a template with the studio photo, the dealer's brand and the car's confirmed facts, writes a caption, then publishes or shares. Templates cost almost nothing to produce because they need no extra AI image processing, so paid plans can include unlimited posters.</p>
<h3>Try the idea</h3>'''+maker+'<p class="note">A rough preview with a drawing in place of the studio photo. The price is an example.</p><div class="phones">'+phone('Pick a template',q1,'Export')+phone('Publish or share (release 2 shown)',q2,'Export')+'</div><h3>Where it can publish</h3>'+table(['Destination','What is possible','When'],[
['Any app on the phone','Native share sheet or save to photos, with the caption copied. Each app decides what it accepts.','Release 1'],
['Instagram',f'Direct publishing for professional (business or creator) accounts; images must be reachable at a public address ({a(META,"Meta")}). Publishing for other people\'s accounts needs Meta\'s app review. Personal accounts use sharing.','Release 2'],
['Facebook Page',f'Direct photo posts with Page permission ({a(FBP,"Meta")}), after app review.','Release 2'],
['Facebook Marketplace',f'No public API found for free vehicle posts ({a(FBD,"overview")}). Prepare photos and text, copy, and open Facebook. Paid vehicle ads can use a catalogue feed.','Assisted in 1, feeds in 2'],
['TikTok',f'Posting API exists; posts stay private until TikTok audits the app ({a(TT,"third-party guide")}).','Later'],
['Google Business Profile',f'Business posts through its API ({a(GBP,"Google")}).','Later'],
['eBay Motors',f'Has listing APIs ({a(EBAY,"eBay")}); needs its own study.','Later'],
['OfferUp, Craigslist','I found no official posting API. Export and copy only.','Assisted'],
])+'<p><b>Rules for posters:</b> price and facts come only from the car record. Do not print monthly payments or down payments until the credit advertising disclosures are approved. Never post without the user\'s tap, except schedules they set up themselves.</p><p><b>Build note:</b> start Meta business verification and app review early, since approval time is outside our control. A paid posting service could shorten the work and adds a monthly cost per account.</p>')

sec('demo','Pricing','Free demo and subscription','<p>Give <b>one whole car free</b>: up to 8 photos, full quality, no card, guest mode. Cropy gives 5 credits, so a dealer can finish a complete listing with us and judge it. The demo includes one poster with a small Sunlane mark; paid plans have unlimited posters with no mark. After that, new edits show a watermarked preview until the user pays.</p>'
+table(['Proposed plan','Monthly','Photos','Per photo','Includes'],[
['Free demo','$0','8 once','–','One car, studio photos, proof view'],['Pack','$14.99 once','25','$0.60','No subscription, credits do not expire'],['Starter','$24.99','60','$0.42','1 user, VIN, listing text'],['Dealer','$79.99','300','$0.27','3 users, video, price cards, feeds'],['Pro','$199.99','1,000','$0.20','10 users, custom showroom, API'],])
+'<p>Unused plan photos roll over for one month. Annual billing at two months free. FlexRate itself uses it as the first account. The Dealer and Pro lines list features that arrive in release 2.</p>'
+'<h3>Does the price cover the AI?</h3><p><b>Only if processing is cheap enough.</b> If every included photo is used, gross margin after a 15% store fee is about 54% on Starter, 36% on Dealer and 20% on Pro at $0.13 a photo. At $0.08 it is about 66%, 55% and 45%. So the bake-off has to land at $0.10 or less, or Pro needs a higher price.</p><p>Published processing prices range from about $0.10 per edit on '+a(PR,"Photoroom's API")+' to about $0.07–0.13 per image on Google\'s image models ('+a(GEM,'pricing')+'; figures I saw came from third-party summaries). Failed tries and our checks add to that.</p>'
+'''<div class="calc">
<label for="price">Plan price per month<output id="o-price"></output><input id="price" type="range" min="15" max="250" step="5" value="80"></label>
<label for="photos">Photos used per month<output id="o-photos"></output><input id="photos" type="range" min="20" max="1000" step="20" value="300"></label>
<label for="unit">AI cost per delivered photo<output id="o-unit"></output><input id="unit" type="range" min="2" max="30" step="1" value="13"></label>
<label for="fee">Store fee<output id="o-fee"></output><input id="fee" type="range" min="0" max="30" step="5" value="15"></label>
<div class="result"><div><span>Left per subscriber each month</span><b id="o-net"></b></div><div><span>Gross margin</span><b id="o-m"></b></div></div>
<p class="note">Before hosting, support, marketing and tax. The 15% default assumes Apple's '''+a(SBP,'small business program')+'''. A free demo of 8 photos costs about 8 times the per-photo figure for every person who tries it.</p></div>''')

sec('tech','Technology','How to build it', '<p>The most important decision: <b>cut the car out and keep its original pixels</b>, then place it in a studio. Asking a generative model to redraw the photo is easier, and it can repaint the car, swap wheels or invent reflections, a failure a dealer reported on '+a(FORUM,'DealerRefresh')+'.</p>'
+'<ol class="road">'+''.join(f'<li><span>{s}</span><div><h4>{t}</h4><p>{d}</p></div></li>' for s,t,d in [
('On phone','Capture and check','Silhouette overlay, blur and framing checks, local queue.'),('Server','Cut out','Segment car, wheels, glass and ground. Send low-confidence results to retry or manual brush.'),('Server','Compose','Match camera height and angle to the studio, add contact shadow and reflection.'),('Server','Brand','Logo, plate cover and banners as separate layers.'),('Server','Verify','Compare car pixels with the original, allowing only declared exposure changes.'),('On phone','Approve and publish','Proof view, then exports and feeds.')])+'</ol>'
+table(['Layer','Choice'],[
['App','A second Flutter app in the same repository, sharing sign-in, design and data packages with the buyer app'],['Backend','Supabase for accounts, dealership separation, storage and job records'],['Processing','A job queue calling a replaceable image provider; self-host later if volume justifies it. Check every model licence for commercial use.'],['Subscriptions','Apple and Google in-app purchases, managed with a service such as RevenueCat. Web billing later, after checking the store rules then in force.'],['VIN','Public NHTSA decoder to start'],['Text','A language model limited to confirmed facts']])
+'<h3>First: a two-week bake-off</h3><p>Before designing screens in detail, shoot 100 real photos on the FlexRate lot: black cars, white cars, glass, wheels with gaps, rain, night. Run them through a hosted editing API, a generative model, an open segmentation model with our own compositing, and Cropy. Score edges, shadow, colour accuracy, seconds and cost blind. <b>If we cannot get close to Cropy here, change the plan before spending on the app.</b></p>')

sec('market','Business','Who pays, and how to reach them', table(['Customer','Why they pay','How to reach'],[
['Independent used car dealers (first target)','No studio, no photographer, little time','Visit lots in Las Vegas, free first car on the spot'],['Dealer photographers and detailers','Serve more lots per day','Reseller pricing'],['Rental and peer-to-peer hosts','Better listings and condition records','Rental and host communities'],['Private sellers','Sell one car faster','App store search, one-off pack'],])
+'<p><b>Brand separately from the dealership.</b> Other dealers are unlikely to upload their stock into a competitor\'s tool. Sell it as <b>Sunlane Studio</b> (sunlanestudio.com showed as unregistered on 4 December 2026; no trademark search done), keep each dealership\'s data private, and consider a separate company. If the client wants the FlexRate name on it, discuss this first.</p>'
+'<h3>Illustrative targets</h3>'+table(['Paying dealers','At an average $70 a month','Yearly'],[['25','$1,750 a month','$21,000'],['100','$7,000 a month','$84,000'],['500','$35,000 a month','$420,000']])+'<p class="note">Arithmetic only, before fees and costs. Not a forecast.</p>')

sec('risks','Risks','Risks and rules',table(['Risk','What to do'],[
['Misleading buyers','Never remove damage. Keep originals. The '+a(EU,'EU AI Act summary I found')+' describes disclosure duties, and a '+a(FB,'vendor blog')+' says Facebook may label AI images. Get US advice too.'],
['Copying Cropy','Compete on the same job with our own name, design, studios and code. Do not reuse its images, backdrops or text.'],
['Marketplace posting','Sources say there is no public API for free Facebook Marketplace vehicle posts ('+a(FBD,'overview')+'). Offer export and ad catalogue feeds; avoid bots.'],
['Cheap rivals','Sell time saved per car and the listing pack, not the edit alone.'],
['AI cost and abuse','Cap the demo, require device checks, rate-limit, watch cost per account.'],
['Store review','Clear subscription terms, restore purchases, account deletion ('+a(APPLE,'guidelines')+').'],
['Photos of people and plates','Blur faces and plates by default; publish a retention policy.'],
]))

sec('plan','Roadmap','Roadmap and decision gates','<p>Estimates for one developer with AI tools.</p><ol class="road">'+''.join(f'<li><span>{w}</span><div><h4>{t}</h4><p>{d}</p></div></li>' for w,t,d in [
('Weeks 1–2','Bake-off and interviews','100 test photos, five dealers shown results. Gate: quality close to Cropy at $0.10 a photo or less.'),('Weeks 3–4','Design','Brand, shot lists, studios, clickable prototype.'),('Weeks 5–14','Release 1','Guest demo, capture, offline queue, studio, proof, VIN, listing text, poster templates, sharing, export, subscriptions. Posters add about two weeks.'),('Weeks 15–16','Beta','FlexRate plus a few outside dealers. Gate: a car finished in under 10 minutes, and some testers pay.'),('Release 2','Teams and listing pack','Direct Instagram and Facebook publishing, seats, video, price cards, own-lot backdrop, interiors, damage report, feeds.'),('Later','Scale','360, web dashboard, API, rental check-in and out.')])+'</ol>'
+'<p>Measure: demo-to-paid rate, seconds per photo, share of photos needing manual fixes, cost per delivered photo, and monthly cancellations.</p>')

sec('partner','Partnership','Working with a friend as the client','<p>You are the development partner and your friend owns the business. Agree these in writing before the build. It protects the friendship.</p>'+table(['Topic','Decide'],[
['Your role','Paid developer, partner with a revenue share, or a mix'],
['Ownership','Who owns the code, the brand, the studios and the subscriber list'],
['Accounts','Apple, Google, Meta and server accounts registered to the owning company, with you as admin'],
['Running costs','Who pays AI processing, hosting, store fees and free demos, with a monthly cap'],
['Money','Fee and milestones, or the share and how it is calculated'],
['Scope','What release 1 includes and how changes are priced'],
['Support','Who answers users and fixes outages'],
['Ending it','What each side keeps if either stops'],
])+'<p class="note">Have a lawyer turn the answers into an agreement.</p>')

sec('ask','Questions','Questions for the client','''<ol>
<li>Is the studio a tool for FlexRate only, or a product sold to other dealers?</li><li>Which comes first, the studio app or the car buyer app? One developer should not start both.</li><li>May it carry its own brand?</li><li>Who pays for AI processing and the free demos, and what is the monthly ceiling?</li><li>Can we shoot 100 test photos on the lot?</li><li>Which social accounts do they have, and are they business accounts with a linked Facebook Page?</li><li>Do they use Cropy now? What do they like and dislike?</li><li>Which marketplaces and inventory system matter most?</li></ol>''')

nav=''.join(f'<a href="#{i}">{n}</a>' for i,n,_ in S)
CSS+='''
.maker{display:grid;grid-template-columns:repeat(auto-fit,minmax(260px,1fr));gap:16px;background:var(--card);border:1px solid var(--line);border-radius:12px;padding:18px}.controls{display:grid;gap:10px;align-content:start}.controls label{font-size:13px;font-weight:700;display:grid;gap:4px}.controls input,.controls select{font:400 15px var(--b);padding:8px 10px;border-radius:8px;border:1px solid var(--line);background:var(--bg);color:var(--fg);width:100%}
.stage{display:grid;place-items:center;min-width:0}.poster{width:min(100%,330px);border-radius:8px;padding:7%;display:flex;flex-direction:column;justify-content:space-between;gap:6px;overflow:hidden;border:1px solid var(--line)}.night{background:#102a38;color:#f3f6f5}.sun{background:#ffc53d;color:#102a38}.day{background:#f3f6f5;color:#102a38}
.kick{font-weight:700;text-transform:uppercase;letter-spacing:.1em;font-size:12px;border-bottom:4px dashed currentColor;padding-bottom:8px}.pcar{font:800 22px/1.1 var(--d);overflow-wrap:anywhere}.pimg{flex:1;min-height:0;display:grid;place-items:center;background:linear-gradient(#eef2f2 65%,#c4cfd0 65%);border-radius:6px;overflow:hidden}.poster .car{width:78%;max-height:100%}.pfoot b{display:block;font:800 28px var(--d);overflow-wrap:anywhere}.pfoot span{font-size:12.5px}
.poster.wide{width:min(100%,420px);padding:4%}.poster.wide .pcar{font-size:16px}.poster.wide .pfoot{display:flex;justify-content:space-between;align-items:baseline;gap:8px}.poster.wide .pfoot b{font-size:20px}.poster.tall{width:min(100%,270px)}
.mini{border-radius:10px;padding:12px;display:grid;gap:3px;justify-items:center;flex:none}.screen .mini small{color:#ffc53d;font-weight:700}.mini b{font:800 17px var(--d)}.mini strong{font:800 22px var(--d)}.mini .car{width:80%;height:70px}.mini .car path{fill:#7fa9b8}
.car path{fill:#1f4a5c}.car circle{fill:#0b1c26;stroke:#cfd8db;stroke-width:4}.car.ghost{width:92%}.car.ghost path,.car.ghost circle{fill:none;stroke:#ffc53d;stroke-width:2.5;stroke-dasharray:7 5}
.view{height:112px;border-radius:10px;display:grid;place-items:end center;padding-bottom:10px;background:#263a44;flex:none}.view.studio{background:linear-gradient(#eef2f2 62%,#cbd5d6 62%)}.view.lot{background:linear-gradient(#9fb4bd 55%,#6f6a62 55%)}
.screen .view+label{margin-top:0}.ok{border-left:4px solid #1f7a6d}.strip,.swatches{display:grid;grid-auto-flow:column;grid-auto-columns:1fr;gap:5px}.strip i,.swatches i{font-style:normal;text-align:center;border:1px solid #d6dfde;border-radius:8px;padding:7px 0;background:#fff;font-weight:600}.strip .d{background:#e0efec}.strip .on,.swatches .on{border:2px solid #102a38}.swatches .s2{background:#102a38;color:#fff}.swatches .s2.on{border-color:#ffc53d}
.shutter{width:56px;height:56px;border-radius:50%;background:#fff;border:5px solid #102a38;margin:6px auto 0;flex:none}
.line{display:flex;justify-content:space-between;background:#fff;border:1px solid #d6dfde;border-radius:9px;padding:7px 10px}.line b{color:#1f7a6d}
.plan{display:grid;grid-template-columns:1fr auto;background:#fff;border:1.5px solid #d6dfde;border-radius:11px;padding:8px 11px;font-weight:700}.plan small{grid-column:1/-1}.plan.on{border-color:#102a38;border-top:6px solid #ffc53d}
'''
JS='''const $=i=>document.getElementById(i),usd=(n,d=0)=>(n<0?'−$':'$')+Math.abs(n).toLocaleString('en-US',{minimumFractionDigits:d,maximumFractionDigits:d});
function calc(){const p=+$('price').value,n=+$('photos').value,u=$('unit').value/100,f=$('fee').value/100,net=p*(1-f)-n*u;$('o-price').textContent=usd(p);$('o-photos').textContent=n;$('o-unit').textContent=usd(u,2);$('o-fee').textContent=$('fee').value+'%';$('o-net').textContent=usd(net,2);$('o-m').textContent=Math.round(net/p*100)+'%';}
function post(){for(const k of ['kind','car','price','dealer'])$('v-'+k).textContent=$('m-'+k).value;const s=$('m-size').value;$('poster').className='poster '+$('m-style').value+(s==='1200/630'?' wide':s==='9/16'?' tall':'');$('poster').style.aspectRatio=s;}
['kind','style','size','car','price','dealer'].forEach(k=>$('m-'+k).addEventListener('input',post));post();
['price','photos','unit','fee'].forEach(i=>$(i).addEventListener('input',calc));calc();
$('chips').addEventListener('click',e=>{const b=e.target.closest('button');if(!b)return;$('chips').querySelectorAll('button').forEach(x=>x.setAttribute('aria-pressed',x===b));document.querySelectorAll('.ideas tbody tr').forEach(t=>t.hidden=b.dataset.f!=='All'&&t.firstElementChild.textContent!==b.dataset.f);});'''
html=f'''<title>Sunlane Studio Exploration</title>
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Bricolage+Grotesque:opsz,wght@12..96,600;12..96,800&family=Figtree:wght@400;600;700&display=swap">
<style>{CSS}</style><div class="wrap"><header><h1>A car photo studio that beats Cropy</h1><p>Study of Cropy AI and the plan for a paid sub-app with a free demo, social posters and publishing. Researched 4 December 2026.</p><div class="lane"></div><nav>{nav}</nav></header>{"".join(b for _,_,b in S)}</div><script>{JS}</script>'''
(here/'sunlane-studio-exploration.html').write_text(html); print(len(html),len(feats))
