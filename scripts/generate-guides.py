from pathlib import Path
from PIL import Image, ImageDraw, ImageFont
from reportlab.lib import colors
from reportlab.lib.pagesizes import A4
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.lib.enums import TA_CENTER, TA_LEFT
from reportlab.lib.units import mm
from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer, Image as RImage, PageBreak, Table, TableStyle, KeepTogether
from pptx import Presentation
from pptx.util import Inches, Pt
from pptx.dml.color import RGBColor
from pptx.enum.text import PP_ALIGN, MSO_ANCHOR
from pptx.enum.shapes import MSO_SHAPE

ROOT=Path(__file__).resolve().parents[1]
SS=ROOT/'SS'; ASSET=ROOT/'assets'
SS.mkdir(exist_ok=True); ASSET.mkdir(exist_ok=True)
ORANGE='#FF5200'; NAVY='#282C3F'; PEACH='#FFEFE7'; BG='#FFFAF7'; MUTED='#777783'; GREEN='#17885D'; RED='#D94B42'; WHITE='#FFFFFF'; BORDER='#F1DED4'
font_regular='C:/Windows/Fonts/arial.ttf'; font_bold='C:/Windows/Fonts/arialbd.ttf'
def F(size,bold=False): return ImageFont.truetype(font_bold if bold else font_regular,size)

def ui_screen(which):
    W,H=720,1480
    im=Image.new('RGB',(W,H),BG); d=ImageDraw.Draw(im)
    def text(x,y,s,size=21,bold=False,color=NAVY): d.text((x,y),s,font=F(size,bold),fill=color)
    def box(x,y,w,h,fill=WHITE,r=22,outline=None,width=2): d.rounded_rectangle((x,y,x+w,y+h),radius=r,fill=fill,outline=outline,width=width)
    def line(x1,y1,x2,y2,fill=BORDER,width=2): d.line((x1,y1,x2,y2),fill=fill,width=width)
    def pill(x,y,label,fill=PEACH,color=ORANGE):
        width=int(d.textbbox((0,0),label,font=F(16,True))[2]+36); box(x,y,width,40,fill,20); text(x+18,y+9,label,16,True,color); return width
    box(26,22,668,1436,BG,36,outline=BORDER,width=2)
    # Brand header and persistent safety state
    box(52,44,52,52,ORANGE,17); text(68,52,'S',31,True,WHITE)
    text(119,47,'SwiggySquad',24,True); text(119,77,'Good food is better together',14,False,MUTED)
    pill(522,52,'Connect Swiggy',WHITE)
    box(52,112,616,48,NAVY,13); text(72,126,'●  Demo mode · orders will not be placed',16,True,WHITE)
    if which=='setup':
        text(56,190,'COLLEGE FOOD, SORTED',15,True,ORANGE)
        text(56,228,'One squad.',43,True); text(56,280,'One delicious',43,True,ORANGE); text(56,332,'order.',43,True)
        text(56,397,'Pick together, stay on budget, split the bill.',18,False,MUTED)
        pill(56,440,'Shared cart'); pill(225,440,'Per-head budget'); pill(441,440,'One delivery')
        box(52,516,616,784,WHITE,24,outline=BORDER)
        text(82,550,'Start your squad',31,True)
        text(82,620,'YOUR NAME',14,True,MUTED); box(82,651,556,62,BG,12,outline=BORDER); text(104,670,'Aanya',19)
        text(82,740,'DELIVERY ADDRESS',14,True,MUTED); box(82,771,556,62,BG,12,outline=BORDER); text(104,790,'College · IIT Bombay, Powai, Mumbai',17)
        box(82,852,556,58,PEACH,12,outline='#ffc9ae'); text(205,869,'◎  Use my current location',18,True,ORANGE)
        text(82,943,'BUDGET PER PERSON',14,True,MUTED); box(82,975,556,62,BG,12,outline=BORDER); text(105,989,'₹',24,True,ORANGE); text(139,991,'350',24,True); text(218,996,'/ person',17,False,MUTED)
        box(82,1070,556,68,ORANGE,14); text(235,1089,'Create a squad  →',21,True,WHITE)
        text(118,1166,'No payment needed to start. Everyone adds their own picks.',14,False,MUTED)
        text(161,1375,'START HERE  ·  SET NAME, ADDRESS AND BUDGET',14,True,ORANGE)
    elif which=='squad':
        text(56,193,'YOUR TABLE',15,True,ORANGE); text(56,227,'Your squad',40,True); pill(562,237,'2 people')
        box(52,300,616,206,WHITE,22,outline=BORDER)
        box(78,329,54,54,ORANGE,27); text(95,337,'A',24,True,WHITE); text(151,329,'Aanya (you)',21,True); text(151,361,'2 items added',15,False,MUTED); text(548,340,'₹428',18,True)
        line(78,407,642,407)
        box(78,430,54,54,'#F4E7FF',27); text(96,438,'R',24,True,'#7143A5'); text(151,429,'Rohan',21,True); text(151,461,'1 item added',15,False,MUTED); text(548,440,'₹179',18,True)
        box(52,533,616,172,WHITE,22,outline=BORDER); text(80,560,'PER PERSON LIMIT',14,True,ORANGE); text(80,591,'₹350',34,True); pill(560,567,'Edit',BG,MUTED); text(80,645,'The menu only shows items within each person’s remaining budget.',15,False,MUTED)
        box(52,730,616,170,PEACH,22); text(82,758,'✉  Bring the squad together',21,True); text(82,799,'Copy one invite link. Friends join from their own device.',16,False,MUTED); box(480,830,152,46,WHITE,12); text(511,843,'Copy link',15,True,ORANGE)
        box(52,935,616,70,ORANGE,14); text(235,955,'Pick your food  →',21,True,WHITE)
        text(56,1051,'INVITE TIP',14,True,ORANGE); text(56,1083,'The invite URL uses your deployed website address.',20,True); text(56,1118,'It should not contain localhost when shared with friends.',17,False,MUTED)
        text(146,1375,'SQUAD  ·  MEMBERS, LIMIT AND INVITE',14,True,ORANGE)
    elif which=='cart':
        text(56,193,'MAKE IT A MEAL',15,True,ORANGE); text(56,227,'Pick your food',38,True); pill(481,237,'Biryani By Kilo')
        box(52,300,616,91,WHITE,18,outline=BORDER); text(80,319,'YOUR BUDGET',14,True,MUTED); text(80,346,'₹0 / ₹350',20,True); text(560,346,'0%',16,True,GREEN)
        box(80,382,550,9,'#EEE8E5',5)
        box(52,426,616,74,PEACH,16); text(77,447,'✦  AI pick',18,True,ORANGE); text(246,450,'Find something in your budget',15,False,MUTED); text(615,447,'→',22,True,ORANGE)
        text(56,530,'Showing items within your remaining budget: ₹350',15,False,MUTED)
        items=[('Paneer Tikka Biryani','₹219','Fragrant rice ? rich paneer'),('Veg Dum Biryani','₹179','Fragrant rice · classic spices'),('Gulab Jamun (2 pcs)','₹89','Warm, syrup-soaked dessert')]
        yy=568
        for n,(name,price,desc) in enumerate(items):
            box(52,yy,616,153,WHITE,18,outline=BORDER)
            box(77,yy+25,22,22,'#FFFFFF',4,outline=GREEN); d.ellipse((84,yy+32,92,yy+40),fill=GREEN)
            text(117,yy+22,name,19,True); text(117,yy+58,price,18,True,ORANGE); text(117,yy+91,desc,14,False,MUTED)
            box(533,yy+47,103,49,PEACH,11); text(556,yy+59,'ADD  +',15,True,ORANGE)
            yy+=171
        box(52,1086,616,235,WHITE,18,outline=BORDER); text(78,1114,'SQUAD PICKS',14,True,ORANGE)
        text(82,1160,'Aanya · Chicken Dum Biryani ×1',16,True); text(551,1160,'₹249',16,True)
        line(78,1201,642,1201); text(82,1221,'Rohan · Veg Dum Biryani ×1',16,True); text(551,1221,'₹179',16,True)
        box(78,1261,564,48,ORANGE,12); text(218,1273,'Build Swiggy cart  →',17,True,WHITE)
        text(152,1375,'SHARED CART  ·  EACH PERSON PICKS WITHIN BUDGET',14,True,ORANGE)
    else:
        text(56,193,'ALL TOGETHER NOW',15,True,ORANGE); text(56,227,'Split the bill',40,True); pill(558,237,'2 people')
        box(52,300,616,516,WHITE,22,outline=BORDER); text(82,330,'ORDER FROM',14,True,MUTED); text(82,360,'Biryani By Kilo',22,True); pill(524,347,'2 diners')
        line(82,410,638,410); text(82,435,'Aanya · Chicken Dum Biryani',16); text(545,435,'₹249',16,True)
        text(82,485,'Rohan · Veg Dum Biryani',16); text(545,485,'₹179',16,True)
        line(82,528,638,528); text(82,553,'Delivery, platform & taxes',16,False,MUTED); text(545,553,'₹62',16,True)
        text(82,606,'Grand total',19,True); text(536,606,'₹490',22,True,ORANGE)
        text(82,653,'Fees split equally across 2 people · ₹31 each',15,False,MUTED)
        line(82,700,638,700); text(82,730,'Aanya pays  ₹280',16,True); text(476,730,'✓ Paid',16,True,GREEN)
        text(82,771,'Rohan pays   ₹210',16,True); text(476,771,'Not paid',15,True,MUTED)
        box(52,846,616,168,PEACH,18); text(82,872,'Free delivery progress',18,True); text(82,909,'₹28 away from the threshold',15,False,MUTED); box(82,950,548,12,'#F7D8C8',6); box(82,950,472,12,ORANGE,6); text(82,977,'Final delivery fee is confirmed in the Swiggy cart.',13,False,MUTED)
        box(52,1047,616,80,'#F3F2F5',14); text(82,1070,'Place order · demo locked',19,True,MUTED); text(82,1100,'Demo mode keeps order placement disabled.',14,False,MUTED)
        text(56,1167,'Each person taps Pay my share to simulate payment.',16,True)
        text(56,1204,'The demo does not collect money or place the order.',15,False,MUTED)
        text(118,1375,'SPLIT & PAY  ·  REVIEW FEES AND PAYMENT STATUS',14,True,ORANGE)
    return im

screens=[('01-start-a-squad.png','setup','Start a squad'),('02-squad-and-invite.png','squad','Squad & invite'),('03-shared-cart.png','cart','Shared cart'),('04-split-and-pay.png','split','Split & pay')]
for filename,key,_ in screens: ui_screen(key).save(SS/filename,optimize=True)

# PDF manual
pdf_path=ASSET/'SwiggySquad-User-Manual.pdf'
styles=getSampleStyleSheet()
styles.add(ParagraphStyle(name='CoverTitle',parent=styles['Title'],fontName='Helvetica-Bold',fontSize=31,leading=36,textColor=colors.HexColor(NAVY),alignment=TA_LEFT,spaceAfter=8))
styles.add(ParagraphStyle(name='Deck',parent=styles['BodyText'],fontName='Helvetica',fontSize=12,leading=18,textColor=colors.HexColor('#656575'),spaceAfter=12))
styles.add(ParagraphStyle(name='H1x',parent=styles['Heading1'],fontName='Helvetica-Bold',fontSize=23,leading=28,textColor=colors.HexColor(NAVY),spaceAfter=8))
styles.add(ParagraphStyle(name='H2x',parent=styles['Heading2'],fontName='Helvetica-Bold',fontSize=13,leading=17,textColor=colors.HexColor(ORANGE),spaceBefore=5,spaceAfter=5))
styles.add(ParagraphStyle(name='Bodyx',parent=styles['BodyText'],fontName='Helvetica',fontSize=9.5,leading=14,textColor=colors.HexColor(NAVY),spaceAfter=5))
styles.add(ParagraphStyle(name='Smallx',parent=styles['BodyText'],fontName='Helvetica',fontSize=8,leading=11,textColor=colors.HexColor('#747483')))
styles.add(ParagraphStyle(name='Callout',parent=styles['BodyText'],fontName='Helvetica-Bold',fontSize=9,leading=14,textColor=colors.HexColor(NAVY),backColor=colors.HexColor(PEACH),borderColor=colors.HexColor('#FFD7C6'),borderWidth=0.7,borderPadding=9,spaceBefore=6,spaceAfter=9))
styles.add(ParagraphStyle(name='Step',parent=styles['BodyText'],fontName='Helvetica',fontSize=9.5,leading=14,textColor=colors.HexColor(NAVY),leftIndent=13,firstLineIndent=-13,spaceAfter=5))
W,H=A4

def page_chrome(canvas,doc):
    canvas.saveState(); canvas.setFillColor(colors.HexColor(ORANGE)); canvas.rect(0,H-5*mm,W,5*mm,stroke=0,fill=1)
    canvas.setFont('Helvetica-Bold',8); canvas.setFillColor(colors.HexColor(NAVY)); canvas.drawString(18*mm,H-14*mm,'SWIGGYSQUAD  /  USER MANUAL')
    canvas.setFont('Helvetica',8); canvas.setFillColor(colors.HexColor('#85838C')); canvas.drawRightString(W-18*mm,10*mm,f'{doc.page}  ·  Demo-safe guide')
    canvas.restoreState()

def P(txt,style='Bodyx'): return Paragraph(txt,styles[style])
def steps(lines): return KeepTogether([P(f'<b>{i+1}.</b> {t}','Step') for i,t in enumerate(lines)])
def screen_img(filename,width=88*mm):
    path=SS/filename; im=Image.open(path); ratio=im.height/im.width
    return RImage(str(path),width=width,height=width*ratio)
def callout(label,text): return P(f'<b>{label}</b>  {text}','Callout')
manual=[]
manual += [Spacer(1,18*mm),P('The group order,\nmade easy.','CoverTitle'),P('A friendly walkthrough for creating a squad, picking within budget, and sharing one food order.','Deck')]
manual += [screen_img('01-start-a-squad.png',68*mm),Spacer(1,3*mm),P('SWIGGYSQUAD  ·  FOOD FOR THOUGHT 2.0','H2x'),P('Start a squad. Share one invite. Let everyone pick their own food and see a clear, fair split.','Bodyx'),callout('Demo safe by default','Demo mode is visible in the app. Payments are simulated and order placement stays disabled when DRY_RUN=true.'),P('Illustrative screen previews are included in the SS folder and used throughout this guide.','Smallx'),PageBreak()]
manual += [P('1  ·  Start your squad','H1x'),P('Set up the shared order in a few taps.','Deck'),steps(['Open SwiggySquad and enter your name.','Choose a saved delivery address, or tap <b>Use my current location</b>. Allow location access, review the address, and complete any blank address fields.','Set the <b>budget per person</b>. The menu filters to items that fit each member’s remaining budget.','Tap <b>Create a squad</b>. Your shared cart opens and your invite link is ready.']),callout('Location privacy','Your browser asks for GPS permission only after you tap the location button. HTTPS is required on deployed websites; localhost is allowed for local development.'),Spacer(1,3*mm),screen_img('01-start-a-squad.png',81*mm),PageBreak()]
manual += [P('2  ·  Invite friends','H1x'),P('A squad works across browser tabs and devices when shared storage is configured on the deployed app.','Deck'),steps(['Tap <b>Invite friends</b> or <b>Copy invite link</b>.','Send the copied link to your group. On Vercel it should use your deployed domain; it must not say localhost.','Friends open the link, enter a name, and join the same cart. Changes appear across tabs as the squad refreshes.']),callout('If a friend sees “Invite link not found”','Check the invite link and confirm Upstash Redis is connected to the Vercel project with its storage URL and write token saved as secret environment variables. Redeploy after changing environment variables.'),Spacer(1,2*mm),screen_img('02-squad-and-invite.png',84*mm),PageBreak()]
manual += [P('3  ·  Pick food together','H1x'),P('Choose one restaurant for the shared Swiggy cart. Each member’s picks and budget remain separate.','Deck'),steps(['Search for a restaurant or pick a cuisine shortcut. Open the restaurant menu.','Add items for yourself. The shared squad list shows who chose each item.','The budget bar tracks your own total. Items above your remaining budget are hidden. Remove an item or ask the squad owner to adjust the per-person budget if needed.','Tap <b>AI pick</b> to get a suggestion that fits the amount you have left.']),callout('Keep everyone’s picks','A squad uses one restaurant at a time. Members’ selections stay in the shared cart; switching to a different restaurant is blocked once picks have been added.'),Spacer(1,1*mm),screen_img('03-shared-cart.png',84*mm),PageBreak()]
manual += [P('4  ·  Review and split','H1x'),P('Build the cart to see the fee details before anyone confirms their simulated share.','Deck'),steps(['Tap <b>Build Swiggy cart</b> after everyone has picked. Review item totals, fees, taxes, and free-delivery progress.','Delivery and shared fees are split equally among members who ordered. Each person taps <b>Pay my share</b> to mark their simulated payment.','When everyone who ordered is marked paid, the place-order button becomes available. In demo mode it remains locked.']),callout('No real payment or order in demo mode','Pay buttons only update the prototype. With DRY_RUN=true, the app does not call Swiggy’s order-placement tool.'),Spacer(1,1*mm),screen_img('04-split-and-pay.png',84*mm),PageBreak()]
manual += [P('5  ·  Live connection & help','H1x'),P('Mock mode is ready for a walkthrough. Live Swiggy MCP access depends on OAuth client approval and the deployment configuration.','Deck'),P('Connect Swiggy','H2x'),P('Tap <b>Connect Swiggy</b> and complete the sign-in flow. If Swiggy says the client is not whitelisted, the OAuth client still needs approval through Swiggy Builders Club. Continue the prototype demo in mock mode while access is pending.','Bodyx'),P('Before sharing a deployed squad','H2x'),steps(['Deploy the current GitHub branch to Vercel.','Connect an Upstash Redis database to the Vercel project. Add the REST URL and write token as secret environment variables.','Redeploy, open the deployed URL, create a fresh squad, and test its invite in a private browser window.']),P('Troubleshooting','H2x'),P('<b>Location not detected:</b> allow location access for the HTTPS website, enable device location services, and try again. A saved address is also available.','Bodyx'),P('<b>Invite not found:</b> verify the shared URL and the Vercel Upstash environment variables; redeploy after updating them.','Bodyx'),P('<b>Connect says unwhitelisted:</b> request OAuth client access from Swiggy Builders Club; this is an account/client approval step.','Bodyx'),P('<b>Menu or MCP issue:</b> use mock mode for the presentation and expand <b>Swiggy MCP activity</b> to see sanitized requests and responses.','Bodyx'),callout('Share a clean demo path','Create a squad → copy invite → join in a second browser → add picks → build cart → review split. Keep the Demo mode banner visible.'),Spacer(1,7*mm),P('Have a good meal together.','H2x')]
SimpleDocTemplate(str(pdf_path),pagesize=A4,rightMargin=18*mm,leftMargin=18*mm,topMargin=21*mm,bottomMargin=17*mm,title='SwiggySquad User Manual',author='SwiggySquad').build(manual,onFirstPage=page_chrome,onLaterPages=page_chrome)

# PowerPoint deck
prs=Presentation(); prs.slide_width=Inches(13.333); prs.slide_height=Inches(7.5)
blank=prs.slide_layouts[6]
def color(hexstr): return RGBColor.from_string(hexstr.lstrip('#'))
def add_rect(slide,x,y,w,h,fill,radius=False,line=None):
    sh=slide.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE if radius else MSO_SHAPE.RECTANGLE, Inches(x), Inches(y), Inches(w), Inches(h)); sh.fill.solid(); sh.fill.fore_color.rgb=color(fill); sh.line.fill.background() if not line else None
    if line: sh.line.color.rgb=color(line); sh.line.width=Pt(1)
    return sh
def textbox(slide,x,y,w,h,text,size=18,bold=False,fg=NAVY,font='Aptos'):
    shape=slide.shapes.add_textbox(Inches(x),Inches(y),Inches(w),Inches(h)); tf=shape.text_frame; tf.word_wrap=True; tf.margin_left=Pt(0); tf.margin_right=Pt(0); tf.margin_top=Pt(0); tf.margin_bottom=Pt(0)
    p=tf.paragraphs[0]; p.text=text; p.font.name=font; p.font.size=Pt(size); p.font.bold=bold; p.font.color.rgb=color(fg); return shape

def slide_base(title,kicker='SWIGGYSQUAD  /  HOW TO USE'):
    s=prs.slides.add_slide(blank); s.background.fill.solid(); s.background.fill.fore_color.rgb=color(BG); add_rect(s,0,0,13.333,.11,ORANGE); textbox(s,.55,.30,12,.23,kicker,9,True,ORANGE); textbox(s,.55,.67,12,.55,title,27,True,NAVY); textbox(s,.55,7.18,12,.15,'FOOD FOR THOUGHT 2.0  ·  Demo payments are simulated  ·  DRY_RUN keeps orders safe',8,False,MUTED); return s

def image_panel(slide,filename,x=8.35,y=1.45,w=4.25,h=5.48):
    pic=slide.shapes.add_picture(str(SS/filename),Inches(x),Inches(y),height=Inches(h));
    ratio=pic.width/pic.height
    if ratio>w/h:
        pic.width=Inches(w); pic.height=Inches(w/ratio)
    else:
        pic.height=Inches(h); pic.width=Inches(h*ratio)
    pic.left=Inches(x+(w-pic.width/Inches(1))/2); pic.top=Inches(y+(h-pic.height/Inches(1))/2)

def bullets(slide,x,y,w,items,size=18,step=.77):
    for i,t in enumerate(items):
        yy=y+i*step; add_rect(slide,x,yy+.02,.35,.35,PEACH,True); textbox(slide,x+.09,yy+.04,.2,.2,str(i+1),10,True,ORANGE)
        textbox(slide,x+.52,yy,w-.52,step-.08,t,size,False,NAVY)

# Cover
s=prs.slides.add_slide(blank); s.background.fill.solid(); s.background.fill.fore_color.rgb=color(BG); add_rect(s,0,0,13.333,.13,ORANGE)
textbox(s,.75,.72,6.8,.3,'SWIGGY FOOD FOR THOUGHT 2.0',12,True,ORANGE); textbox(s,.75,1.48,6.8,1.55,'One squad.\nOne delicious order.',34,True,NAVY); textbox(s,.75,3.35,5.9,.9,'A quick guide to group ordering with personal picks, a budget guardrail and a fair bill split.',19,False,MUTED)
for i,label in enumerate(['SHARED CART','PER-HEAD BUDGET','ONE DELIVERY']):
    x=.75+i*2.05; add_rect(s,x,4.55,1.83,.48,PEACH,True); textbox(s,x+.12,4.71,1.65,.18,label,9,True,ORANGE)
image_panel(s,'01-start-a-squad.png',8.1,.55,4.45,6.35); textbox(s,.75,6.48,6.8,.3,'USER WALKTHROUGH  ·  MOCK MODE READY',10,True,NAVY)

s=slide_base('Start with a name, address and budget'); bullets(s,.75,1.65,6.8,['Enter your name and select a saved address, or request your current location.','Set a per-person budget. Menu choices are filtered to each member’s remaining amount.','Create the squad. Your invite link is ready to copy.'],19,.95); add_rect(s,.75,5.0,6.9,.95,PEACH,True); textbox(s,1.0,5.18,6.4,.58,'Location access is requested only after you tap the button. Deployed sites need HTTPS.',13,True,NAVY); image_panel(s,'01-start-a-squad.png')
s=slide_base('Share one invite with the whole group'); bullets(s,.75,1.72,6.8,['Copy the invite link from the squad screen.','Friends open it on their device and join with a name.','The shared cart refreshes across browser tabs.'],19,1.0); add_rect(s,.75,5.0,6.9,.95,PEACH,True); textbox(s,1.0,5.18,6.4,.58,'On the deployed app, check that your link uses the Vercel domain—not localhost.',13,True,NAVY); image_panel(s,'02-squad-and-invite.png')
s=slide_base('Pick food while each person stays on budget'); bullets(s,.75,1.68,6.8,['Search a restaurant and browse its menu.','Every member adds their own items to the shared order.','The budget bar tracks your total; over-budget items do not appear.','Use AI pick for a suggestion that fits what you have left.'],17,.82); image_panel(s,'03-shared-cart.png')
s=slide_base('Review the bill and split the shared fees'); bullets(s,.75,1.68,6.8,['Build the Swiggy cart to review items, fees and threshold progress.','Delivery and other shared fees are divided among people who ordered.','Each member taps Pay my share to simulate payment.'],17,.92); add_rect(s,.75,5.05,6.9,.95,PEACH,True); textbox(s,1.0,5.23,6.4,.6,'Demo mode simulates payment. DRY_RUN prevents the order placement call.',13,True,NAVY); image_panel(s,'04-split-and-pay.png')
s=slide_base('Use mock mode now; connect live Swiggy when approved'); bullets(s,.75,1.62,6.9,['Mock mode provides sample restaurants and menus for a reliable demo.','If sign-in says the client is not whitelisted, request Swiggy Builders Club approval.','For Vercel invites, attach Upstash Redis and save its REST URL and write token as secrets.','Open Swiggy MCP activity to show sanitized calls and responses.'],16,.89); add_rect(s,.75,5.65,6.9,.62,PEACH,True); textbox(s,1.0,5.82,6.4,.24,'SAFE DEMO  ·  Keep the Demo mode banner visible.',12,True,ORANGE); image_panel(s,'04-split-and-pay.png')
s=slide_base('Two-minute demo path'); bullets(s,.85,1.75,11.5,['Create a squad as Aanya with a ₹350 budget.','Copy the invite; open a private window and join as Rohan.','Choose a restaurant and add one item from each person.','Show the budget bars and per-person picks updating.','Build the cart, review the split, simulate payment, and open MCP activity.'],18,.82); add_rect(s,.85,6.0,11.55,.65,NAVY,True); textbox(s,1.1,6.19,11.0,.22,'No real payment is collected. No order is placed while DRY_RUN=true.',12,True,WHITE)

ppt_path=ASSET/'SwiggySquad-Quick-Guide.pptx'; prs.save(ppt_path)
print('Created',pdf_path,pdf_path.stat().st_size,'bytes')
print('Created',ppt_path,ppt_path.stat().st_size,'bytes')
print('Screenshots:',*[x[0] for x in screens])
