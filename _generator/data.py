# Wilford Propane Gas — facts for the RGWebD design preview. Every line traces to notes.md / wilfordpropane.net / Google / Facebook.
NAME="Wilford Propane Gas"
REPO="wilfordpropane-demo"; BASE=f"https://rgwebd.github.io/{REPO}/"
STREET="706 Kingsley Ave"; CITY="Orange Park"; REGION="FL"; ZIP="32073"; ADDR=f"{STREET}, {CITY}, {REGION} {ZIP}"
PHONE="(904) 264-2311"; TEL="tel:+19042642311"; SMS="+19042642311"
LAT=30.16544; LNG=-81.70969
GMAPS="https://maps.app.goo.gl/waaReD79wJpLy78W6"
DIR="https://www.google.com/maps/dir/?api=1&destination=706+Kingsley+Ave,+Orange+Park,+FL+32073"
MAPEMBED="https://www.google.com/maps?q=Wilford+Propane+Gas,+706+Kingsley+Ave,+Orange+Park,+FL+32073&z=15&output=embed"
FB="https://www.facebook.com/WilfordPropaneGas"; TW="https://twitter.com/WilfordPropane"; SITE_OLD="http://wilfordpropane.net"
TAGLINE="Your Local, Family-Owned, Full-Service Propane Provider"   # their site
AREAS=["Orange Park","Jacksonville","Green Cove Springs","Ponte Vedra Beach","North Florida"]   # their site title
# hours: Mon–Fri 8–5, closed Sat & Sun (Google + hours sign photo). JS day index 0=Sun
HOURS=[(1,"Monday","8 AM – 5 PM"),(2,"Tuesday","8 AM – 5 PM"),(3,"Wednesday","8 AM – 5 PM"),(4,"Thursday","8 AM – 5 PM"),(5,"Friday","8 AM – 5 PM"),(6,"Saturday","Closed"),(0,"Sunday","Closed")]
# exact phrases from wilfordpropane.net
RINNAI_CLAIM="A Rinnai Tankless Water Heater Authorized Dealer"   # home slider alt text
RINNAI_CERT="Rinnai Certified Dealer"                             # home page list
BGE_CLAIM="A Big Green Egg Authorized Dealer"                     # home slider alt text
EMERG="We also offer 24-hour emergency on-call service which is available to all of our customers, commercial and residential alike."  # services page
# positive Google reviews, verbatim (first names as shown)
REV=[
 ("Tommy","Hands down, The best propane service around. Reliable, fair, honest people."),
 ("Kaleb","Awesome experience with these folks. Thomas was extremely informative and quick in helping me re-certify my propane tanks."),
 ("James","Great service. They hooked up my fireplace with a two bottle system that I like a lot. Their price was cheaper than a competitor's quote also."),
 ("Bryan","I have had great service with them. They come right out when I need them, prices are good, technicians are knowledgeable."),
 ("Tim","Cheaper than the tank exchanges at major retailers and you get more for your money when you just refill a good, used tank. Well worth it, nice people too."),
 ("Jane","They were able to fix our RV propane leak in a matter of minutes and with a fill of propane it was relatively inexpensive.  Great service."),
 ("Austin","Very helpful in pinch, the two ladies working the office are amazing."),
 ("Jim","WOW!   Great customer service!  Just got off the phone with Tomi who walked me through the whole process of curing my gas service problems with another supplier."),
 ("Jerome","They are always very friendly and there prices are competitive"),
]
# FAQ adapted from wilfordpropane.net/faq.html plus their services page
FAQ_BIZ=[
 ("Can I switch to Wilford Propane if another company installed my tank?","Yes. Their site says many propane users assume they must stay with the company that installed their tank, and that this is not true: you can switch to Wilford Propane Gas at any time, and they will even contact your current propane company and cancel the existing service."),
 ("Do I have to buy my tank?","No. You can rent or own your tank, buried or above ground. If you rent, Wilford Propane takes care of all upkeep, repairs and even replacement of the tank for the life of your service with them."),
 ("How does delivery work?","Residential customers can order gas on a will-call basis when they need it, or be put on an automatically scheduled route that Wilford monitors so you never run out. Commercial customers are always put on a scheduled route for uninterrupted service."),
 ("Do you offer emergency service?","Yes. Wilford Propane offers 24-hour emergency on-call service, available to all of their customers, commercial and residential alike."),
 ("Can you fill my portable tank or RV?","Yes. The fill station at the Orange Park store fills all portable cylinders, RVs and commercial vehicles on site. Everything is weighed and checked before filling to make sure your tank is in date, safe and filled to capacity, and you only pay for what they pump."),
 ("When does a propane cylinder need recertifying?","Cylinders are required to be recertified 12 years after their manufacture date. Wilford offers recertification for all size cylinders, plus valve replacement and other cylinder repairs."),
 ("I'm building a new home. When should I plan for propane?","During construction. Their site notes it is more efficient and cost-effective to have a home piped and prepared for propane while it is being built. They work with builders: just tell your builder you want gas. Tanks can go underground or above ground."),
 ("Who services gas appliances?","Wilford has its own full service department. Their qualified technicians keep training on new gas appliances, can service any gas appliance, and never sub out their work."),
]
FAQ_PROPANE=[
 ("What is propane?","Propane, sometimes known as liquefied petroleum gas or LPG, is a gas normally compressed and stored as a liquid. It is nontoxic, colorless and virtually odorless; an identifying odor is added so it can be detected. It is most commonly used for space and water heating, cooking, and as fuel for engines such as forklifts."),
 ("Where does propane come from?","Propane is primarily a byproduct of domestic natural gas processing, though some is produced from crude oil refinement."),
 ("Who uses propane?","Propane is used in 48 million households as well as many businesses for water and space heating, indoor and outdoor cooking, clothes drying and backup power."),
 ("Is propane clean?","Yes. Propane was listed as an approved clean fuel in the Clean Air Act of 1990, and using it reduces greenhouse gas, carbon dioxide, carbon monoxide and nitrogen oxide emissions."),
 ("Is propane imported?","No. Propane is American-made, and the U.S. is propane's leading producer. Nearly 50,000 workers across the U.S. are employed in propane production, transportation and distribution."),
 ("Is propane affordable?","Their FAQ notes propane prices are typically lower than those of gasoline, diesel fuel and home heating oil due to the growing supply. Call for current pricing."),
]
# ---------- wilfordpropane.net/products.html + services.html: full inventory (wording kept close to the source) ----------
PROD_INTRO="We offer a wide variety of propane products both in our showroom and available for quick ordering. From appliances and fireplaces to grills, smokers, and firepits, Wilford Propane is your one source for all of your propane needs."
RINNAI_URL="https://www.rinnai.us/"; WMH_URL="http://www.whitemountainhearth.com/wmh/"; BGE_URL="http://www.biggreenegg.com/"; TRAEGER_URL="http://www.traegergrills.com/"
RINNAI_TXT="Rinnai Tankless Water Heaters produce an unlimited supply of hot water, and only burn gas when hot water is needed. These units can be placed where your existing hot water heater is, or even hidden inside the wall. Visit Rinnai for more information, then call the office to meet with Wilford’s Rinnai certified technicians, who can help you decide which model is best for you."
RINNAI_PTS=["Rinnai Certified Dealer","Unlimited hot water","Uses up to 40% less energy","No standing pilot light","Interior or exterior models","Size of a small suitcase"]   # home page list
APPL=[("water","Standard water heaters","A 50-gallon propane water heater will give you twice the amount of hot water than an equivalent electric water heater in half the time."),
 ("stove","Propane stoves","Propane stoves provide a better cooking source than electric stoves, with no temperature fluctuations or hot spots. And when you experience a significant power loss, your stove still functions."),
 ("dryer","Clothes dryers","According to the U.S. Department of Energy, propane dryers dry clothes more efficiently and are less expensive to operate: about half the cost of electric dryers. The moist heat of propane dryers is less likely to burn or discolor fabrics than the heat produced by electric dryers."),
 ("gen","Back-up power generators","On average, a 250-gallon propane tank fueling a seven-kilowatt standby generator would provide enough electricity to power a home for five days, while a 500-gallon underground tank would provide 11 days of power.")]
FP_INTRO="A new line of direct-vent gas fireplace inserts can convert a messy, inefficient wood-burning fireplace into a clean-burning, reliable heat source that also saves energy."
FP_PTS=["Vent-free or direct-vent","Outdoor models available","Consistent, controllable heat","Works during power outages","Significantly warmer &amp; more energy efficient than wood or electric"]   # home page list
FP=[("White Mountain Hearth","Fireplaces","White Mountain Hearth fireplaces combine modern technology with traditional venting to create the appearance and performance of a conventional fireplace, but with the convenience of gas. Display models are at the Orange Park store."),
 ("Breckenridge","Propane fireplaces","The Breckenridge line of propane fireplaces is “nothing short of true elegance.” See the display models at Wilford Propane Gas, or call for more information."),
 ("White Mountain Hearth","Stoves","Traditionally styled stoves containing a strikingly detailed ceramic fiber gas log set. The result is an attractive, efficient heater that lends elegance to any decor."),
 ("Fire glass","Fireplace burners","Fireplaces can be transformed into a work of art: specially formulated tempered glass is poured over a gas burner in your fireplace. Simply flip a switch and enjoy your new centerpiece."),
 ("White Mountain Hearth","Propane log sets","Enjoy your fireplace but hate the hassle of real wood? Replace your logs with a White Mountain Hearth propane log set: realistic and practical, with safety features to protect your family, and the look and feel of a real wood fireplace.")]
BGE_TXT="The Big Green Egg is “the most unique barbecue product on the market, with unmatched flexibility and capabilities that surpass all other conventional cookers combined.” It is a smoker, a grill, and an oven. You can cook literally any food on it year round, from appetizers to entrees to desserts."
TRAEGER_TXT="Traeger Wood Pellet Grills are “some of the finest grills in the world.” From the Lil Tex to the built-in models, Traeger has you covered."
TRAEGER_LINES=["Lil Tex","Built-in models","Traeger Commercial Grills"]
TRAEGER_COMM="Traeger Commercial Grills: two independently operating units let you manage separate food items simultaneously, or use only the space you need. “This is the most versatile barbecue trailer in the world!”"
GRILL_TXT="Wilford Propane carries several brands of top-of-the-line grills: Big Green Egg, Traeger, Broilmaster and Blaze, to name a few. With years of BBQ experience, the employees at Wilford’s can help you find the perfect grill, smoker or BBQ combo that is just right for you."
KITCHEN_TXT="Creative Design Space offers a full range of outdoor kitchens. Wilford Propane Gas makes sure your propane needs are covered by working with Creative Design Space throughout the process. Kiplinger recommends getting a professional involved to properly locate your outdoor kitchen, so you get the most out of it."
CHIMINEA=[("Design","Rugged grape-leaf design"),("Body","Cast aluminum"),("Burner","Cast iron, with realistic gas logs"),("Debris","Safety screen and removable lid keep leaves and debris out, so the fire is ready at a moment’s notice"),("Ignition","Piezo igniter"),("Flame control","Manual, from low (27,000 BTU/LP) to high (32,000 BTU/LP)")]
POOL_TXT="Propane offers the perfect energy source for your pool or spa heater. Simply put, propane is cheaper and more efficient than electric."
SHOWROOM_TXT="Shopping for a new fireplace insert? How about a new grill or BBQ accessory? Wilford Propane has a beautiful showroom that offers its customers a hands-on demonstration of all their gas products. Learn about the different types of fireplace burners offered and choose the one you want from many of the burning displays in the store."
SHOWROOM_PTS=["Live-burn fireplace displays","Big Green Egg, Broilmaster, Traeger wood pellet smokers","Custom hose assemblies","Cylinder fills, recertification and repairs","Full line of accessories"]   # home page list
SHOP_LOCAL="Stop in today and take advantage of the savings you get when you shop locally!"
ALT_FUEL="Propane is now the most widely used alternative fuel in residential homes because it’s safe, cost-efficient, and offers lower carbon emissions. From energy-efficient tankless water heaters to stylish stainless-steel appliances, propane products offer you exceptional performance at a much lower cost than electricity."
CAMPING="Portable propane tanks are indispensable when camping, providing fuel for portable grills, generators, lanterns, and heaters."
SWITCH_TXT="Experience the quality of service and affordability of a locally owned and operated company. You can switch your service to Wilford Propane Gas at any time and save money, and they make switching smooth and easy."
