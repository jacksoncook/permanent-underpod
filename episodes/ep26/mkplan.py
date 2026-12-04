import json, os
W = os.getcwd(); EP = "/Users/jcook/Personal/permanent-underpod/episodes/ep26"
SC = "/Users/jcook/Personal/permanent-underpod/media/ep26/raw/Untitled_recording-chris-screen-00h_39m_02s_550ms-StreamYard.mp4"
BITE = "/Users/jcook/Personal/permanent-underpod/media/brand/likesub/likesub-bite-%s.mp4"
ANCHOR = 2342.034
LT = [("intro","EPISODE 26","THE NSA SAYS CHANGE THE LOCKS","INTRO_A",18.0),
 ("nsa","THE NSA ADVISORY","MOVE TO POST-QUANTUM CRYPTOGRAPHY. NOW.","NSA_A",76.0),
 ("hype","THE BUILD-UP","TWO WEEKS OF VAGUE POSTS, THEN A PAPER","NSA_B",174.0),
 ("lines","READING BETWEEN THE LINES","WHAT IF THE BREAK ISN'T QUANTUM AT ALL?","NSA_B",300.0),
 ("hints","THE HINTS","A NEW PAPER, AND MODELS THAT REFUSE","NSA_B",392.0),
 ("perp","PERP OF FORTUNE","LONG CLOUDFLARE 10×  ·  BITCOIN DOWN","PERP",2279.0),
 ("btc","WHAT BITCOIN DOES NOW","THE FIX IS EASY. THE OLD COINS ARE THE FIGHT.","BTC_B",709.0),
 ("satoshi","SATOSHI'S COINS","BURN THEM, OR LET THEM BE STOLEN?","BTC_B",858.0),
 ("harvest","HARVEST NOW, DECRYPT LATER","HAS IT ALL BEEN COLLECTED ALREADY?","BTC_B",1133.0),
 ("pq","THE NEW ALGORITHMS","ARE THEY SAFE? THERE'S NO FREE LUNCH.","PQ",1303.0),
 ("poll","THE POLL","TEAM BURN, OR TEAM LET THE HACKERS TAKE THEM?","POLL",1422.0),
 ("drake","JUSTIN DRAKE APOLOGY FORM","HE SAID BUNKER MODE. HE WAS RIGHT.","POLL",1681.0),
 ("stable","STABLECOINS","IF A CHAIN FORKS, THE ISSUER PICKS THE WINNER","WHITE_A",1985.0),
 ("gem","TYLER VS. GOOGLE","NOT BANNED. WARNED.","GEM_A",2424.5),
 ("seeds","CALL ME ISHMAEL","BITCOIN KEYS MADE FROM FAMOUS PHRASES","GEM_A",2592.0),
 ("neon","GOOGLE'S NEW MODEL","IS IT ACTUALLY GOOD?","GEM_B",2821.0),
 ("amzn","AMAZON'S OPEN MODEL","THE BEST AMERICAN OPEN WEIGHTS?","GEM_D",2995.0),
 ("encl","PRIVATE INFERENCE","MODELS INSIDE NITRO ENCLAVES","ENCL",3131.0),
 ("prax","WITNESS ENCRYPTION","PRAXIS AND THE TRUSTLESS BITCOIN BRIDGE","ENCL",3289.0),
 ("bets","PREDICTION MARKETS","TYLER'S TENNIS MODEL VS. TYLER'S HEART","BET",3801.0)]
ST = [("coldopen","EPISODE 26","In this pod…","COLD_D",None,6,"st"),
 ("tease","PERP OF FORTUNE","last week's flip result lands at the end","COLD_C",None,8,"st"),
 ("galaxy","THE LATTICE PAPER","the attack needs a computer the size of a galaxy","NSA_B",240.0,7,"st"),
 ("picker","TODAY'S PICKER","Claude Fable went long Cloudflare","PERP",2353.0,7,"st2"),
 ("eight","TYLER'S COUNT","8 million bitcoin sit behind an exposed public key","BTC_B",764.0,8,"st2"),
 ("cheese","CHRIS","\"government cheese, government Bitcoin\"","BTC_B",1095.0,6,"st2"),
 ("sigs","SIGNATURE SIZE","about 1,000 bytes vs. 32 today","PQ",1391.0,7,"st2"),
 ("forks","TYLER'S CALL","two forks: one burns the coins, one lets them go","POLL",1492.0,8,"st2"),
 ("white","WHITE PILL","AI could invent better cryptography","WHITE_A",1948.0,7,"st2"),
 ("email","GOOGLE, TWO DAYS LATER","\"don't do that ever again, or we'll ban you\"","GEM_A",2657.5,7,"st2"),
 ("soul","TYLER","\"they think Claude has a soul\"","ENCL",3167.0,6,"st2"),
 ("gb","PRAXIS","the proof shrank to about 8 GB","ENCL",3416.0,7,"st2"),
 ("heart","CHRIS","\"never follow your heart\"","BET",3923.0,6,"st2"),
 ("won","CORRECTION","last week's flip won $38. We said it lost.","BET",3993.0,8,"st2")]
brand = {"show":"UNDERPOD","show_main":"UNDERPOD","accent":[255,210,74],"source":f"{W}/src/jackson_720.mp4",
 "title_card":{"bg_frame":600,"line":"EPISODE 26   ·   The NSA Says Change the Locks","dur":4.5},
 "end_card":{"bg_frame":3990,"kicker":"NEXT WEEK ON","lines":["Perp of Fortune  ·  Did the Bitcoin flip land?","Not financial advice. Our opinions are ours, not our employers'."],"cta":"LIKE  +  SUBSCRIBE","dur":7},
 "lower_thirds":[{"name":n,"kicker":k,"title":t} for n,k,t,_,_ in LT],
 "stats":[{"name":n,"kicker":k,"main":m} for n,k,m,*_ in ST],
 "thumbnail":{"text":os.environ.get("THUMB_TEXT","CHANGE THE LOCKS. NOW."),"out":"/Users/jcook/Personal/permanent-underpod/media/ep26/ep26-thumbnail.png",
  "faces":[{"track":"chris","t":float(os.environ.get("THUMB_C",2320.5)),"cx":640,"top":60,"h":660},
           {"track":"jackson","t":float(os.environ.get("THUMB_J",1109)),"cx":240,"top":130,"h":590},
           {"track":"tyler","t":float(os.environ.get("THUMB_T",1105.6)),"cx":1040,"top":140,"h":580}]}}
json.dump(brand, open(f"{EP}/brand.json","w"), indent=1, ensure_ascii=False)
def hard(i, m0, m1, mute=()):
    return {"id":i,"m0":m0,"m1":m1,"hard_m0":True,"hard_m1":True,"mute":[list(x) for x in mute]}
blocks = [hard("COLD_D",2309.55,2319.28),
 hard("COLD_A",1095.03,1108.2,[("chris",1092.0,1100.3),("jackson",1092.0,1094.5)]),
 hard("COLD_B",2652.82,2660.9),
 hard("COLD_C",3155.45,3180.1,[("tyler",3177.72,3180.3)]),
 {"id":"CARD_TITLE","card":"card_title.mov"},
 {"id":"INTRO_A","m0":1.4,"m1":43.05,"hard_m1":True},
 {"id":"INTRO_B","m0":52.4,"m1":58.67,"hard_m0":True},
 {"id":"BITE1","insert":BITE % "short"},
 {"id":"NSA_A","m0":60.17,"m1":128.61},
 {"id":"NSA_B","m0":155.68,"m1":575.05,"hard_m0":True,"hard_m1":True},
 {"id":"PERP","m0":2271.7,"m1":2419.45},
 {"id":"BTC_A","m0":615.7,"m1":639.13},
 {"id":"BTC_B","m0":705.3,"m1":1245.2},
 {"id":"PQ","m0":1293.5,"m1":1409.9},
 {"id":"POLL","m0":1413.6,"m1":1800.87,"hard_m0":True,"hard_m1":True,"mute":[["jackson",1413.0,1415.4]]},
 {"id":"WHITE_A","m0":1942.25,"m1":2098.55,"hard_m1":True},
 {"id":"WHITE_B","m0":2194.83,"m1":2257.6,"hard_m0":True},
 {"id":"GEM_A","m0":2420.8,"m1":2775.4},
 {"id":"GEM_B","m0":2819.2,"m1":2868.35,"hard_m0":True},
 {"id":"GEM_C","m0":2874.38,"m1":2950.66,"hard_m1":True},
 {"id":"GEM_D","m0":2958.05,"m1":3087.55,"hard_m0":True},
 {"id":"ENCL","m0":3127.19,"m1":3521.0,"hard_m0":True},
 {"id":"ETH","m0":3741.0,"m1":3757.25},
 {"id":"BET","m0":3797.95,"m1":4039.9,"hard_m0":True,"mute":[["chris",3797.5,3799.0],["tyler",3797.5,3799.0]]},
 {"id":"BITE2","insert":BITE % "full"},
 {"id":"CARD_END","card":"card_end.mov"}]
B = {b["id"]: b for b in blocks}
CROP = [452,215,966,150]; FULL = [928,522,495,125]
def corner(b, a, z, anchor=ANCHOR):
    return {"file":SC,"block":b,"m0":a,"m1":z,"anchor":anchor,"mode":"corner","crop":CROP}
def full(b, a, z):
    return {"file":SC,"block":b,"m0":a,"m1":z,"anchor":ANCHOR,"mode":"full","crop":FULL}
pips = [full("PERP",2342.6,2350.5), corner("PERP",2350.5,2419.45)]
replay = 80.0
for b in ("BTC_A","BTC_B","PQ","POLL","WHITE_A","WHITE_B"):
    pips.append(corner(b, B[b]["m0"], B[b]["m1"], B[b]["m0"] - replay))
    replay += B[b]["m1"] - B[b]["m0"]
assert replay < 1690
for b in ("GEM_A","GEM_B","GEM_C","GEM_D","ENCL","BET"):
    pips.append(corner(b, B[b]["m0"], B[b]["m1"]))
pips += [corner("ETH",3741.0,3746.6), full("ETH",3746.6,3752.3), corner("ETH",3752.3,3757.25)]
ov = [{"name":"st_coldopen","block":"COLD_D","rel":0.0,"dur":6,"kind":"st"},
      {"name":"st_tease","block":"COLD_C","rel":15.5,"dur":8,"kind":"st"}]
for n,k,t,b,m in LT: ov.append({"name":f"lt_{n}","block":b,"m":m,"dur":6,"kind":"lt"})
for n,k,mn,b,m,d,kind in ST[2:]: ov.append({"name":f"st_{n}","block":b,"m":m,"dur":d,"kind":kind})
force = [{"m0":2309.55,"m1":2319.28,"type":"solo","people":["chris"]},
         {"m0":1095.03,"m1":1106.2,"type":"solo","people":["tyler"]},
         {"m0":2652.82,"m1":2660.9,"type":"solo","people":["tyler"]},
         {"m0":3155.45,"m1":3168.0,"type":"solo","people":["tyler"]},
         {"m0":3168.0,"m1":3180.1,"type":"duo","people":["tyler","chris"]},
         {"m0":1.4,"m1":8.0,"type":"solo","people":["jackson"]},
         {"m0":1413.6,"m1":1419.0,"type":"solo","people":["tyler"]},
         {"m0":4029.5,"m1":4039.9,"type":"trio"}]
plan = {"blocks":blocks,
 "protect":[[2309.55,2319.28],[1095.03,1108.2],[2652.82,2660.9],[3155.45,3180.1],[1.4,12.0],[2341.0,2351.0],[4028.0,4040.0]],
 "force_shots":force,
 "face_cx":{"jackson":680,"chris":560,"tyler":800},"panel_order":["jackson","chris","tyler"],
 "params":{"idle_gain":0.12,"group_thresh":0.25,"group_hold":1.0,"react_thresh":0.6,"min_shot":3.0,"gain_target":0.022,"dead_air_min":1.2,"dead_air_keep":0.4,"dead_air_net":0.6},
 "gain_spans":{"jackson":[[16,42],[1131,1158],[2278,2300],[3000,3018]],"chris":[[74,120],[396,430],[1990,2040],[2330,2370]],"tyler":[[180,230],[720,760],[2520,2560],[3340,3380]]},
 "pips":pips,"overlays":ov,
 "sheet":[{"label":"Cold open","block":"COLD_D"},{"label":"Title","block":"CARD_TITLE"},
  {"label":"Six months of Underpod, and the NSA says hurry","block":"INTRO_A"},
  {"label":"What the NSA advisory actually says","block":"NSA_A"},
  {"label":"The build-up: vague posts and a galaxy-sized computer","block":"NSA_B"},
  {"label":"Reading between the lines: is the break even quantum?","block":"NSA_B","m":280.0},
  {"label":"The hints: a new paper and models that refuse","block":"NSA_B","m":386.0},
  {"label":"Perp of Fortune: long Cloudflare 10×, Bitcoin down","block":"PERP"},
  {"label":"What Bitcoin does now","block":"BTC_A"},
  {"label":"Satoshi's coins: burn them or let them be stolen?","block":"BTC_B","m":856.0},
  {"label":"Government cheese, government Bitcoin","block":"BTC_B","m":1072.0},
  {"label":"Harvest now, decrypt later","block":"BTC_B","m":1130.0},
  {"label":"Are the new algorithms safe?","block":"PQ"},
  {"label":"The poll: team burn or team let the hackers take them","block":"POLL"},
  {"label":"Justin Drake apology form","block":"POLL","m":1676.0},
  {"label":"White pill: AI invents better cryptography","block":"WHITE_A"},
  {"label":"Stablecoin issuers pick the winning fork","block":"WHITE_A","m":1981.0},
  {"label":"Tyler vs. Google: the warning email","block":"GEM_A"},
  {"label":"Is Google's new model actually good?","block":"GEM_B"},
  {"label":"Amazon's open-weight model","block":"GEM_D","m":2992.0},
  {"label":"Private inference, and Claude in a hot car","block":"ENCL"},
  {"label":"Witness encryption: Praxis and the trustless bridge","block":"ENCL","m":3285.0},
  {"label":"The Bitcoin flip goes live","block":"ETH"},
  {"label":"Tyler's tennis betting model","block":"BET"},
  {"label":"Perp final: last week actually won","block":"BET","m":3964.0},
  {"label":"Like and subscribe","block":"BITE2"},
  {"label":"End card","block":"CARD_END"}]}
json.dump(plan, open(f"{EP}/remote_plan.json","w"), indent=1, ensure_ascii=False)
R = {"out":"/Users/jcook/Personal/permanent-underpod/media/ep26/Underpod - Ep 26 (Final Cut).mp4",
 "chain":"highpass=f=80,afftdn=nr=14:nf=-50:tn=1,volume=8dB,adynamicequalizer=dfrequency=6800:dqfactor=2.5:tfrequency=6800:tqfactor=2.5:mode=cutabove:threshold=0.01:ratio=4:range=8:attack=2:release=40,acompressor=threshold=-20dB:ratio=3:attack=15:release=250:knee=6,treble=f=9500:width_type=q:w=0.8:g=1.5,loudnorm=I=-16:TP=-1.5:LRA=5",
 "target_lufs":-11.8,"limit":0.7,
 "logo":{"file":"logo.png","width":170,"alpha":0.8,"hide_during":["CARD_TITLE","CARD_END","BITE1","BITE2"]},"sfx":[],"anim":[]}
if not os.path.exists(f"{EP}/render.json"):
    json.dump(R, open(f"{EP}/render.json","w"), indent=1)
