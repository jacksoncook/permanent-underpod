import json, os
W = os.getcwd(); EP = "/Users/jcook/Personal/permanent-underpod/episodes/ep27"
SC = "/Users/jcook/Personal/permanent-underpod/media/ep27/raw/Untitled_recording-chris-screen-00h_22m_04s_129ms-StreamYard.mp4"
INS = W + "/ins/%s.mov"
ANCHOR = 1323.798
LT = [("intro","EPISODE 27","BITCOIN CHANGES THE LOCKS","INTRO",27.0),
 ("plan","THE BITCOIN PLAN","NINE DEVS AND A NEW OUTPUT TYPE","B1",76.0),
 ("shrincs","THE NEW SIGNATURES","HASH-BASED, OR A 512-BIT CURVE","B2",224.0),
 ("fight","THE FIGHT","KEEP THE OLD CURVE, OR DROP IT?","B2",348.0),
 ("migrate","THE MIGRATION","HOW LONG TO MOVE EVERY COIN?","B3",527.5),
 ("satoshi","SATOSHI'S COINS","DO THEY HIT THE MARKET ALL AT ONCE?","B4A",729.0),
 ("lattice","WAIT A MINUTE","WHY IS NOBODY TALKING ABOUT LATTICES?","B4A",813.0),
 ("eth","ETHEREUM","THREE CURVES TO REPLACE, NOT ONE","B4B",967.0),
 ("perp","PERP OF FORTUNE","SHORT ETH 25×  ·  BITCOIN DOWN","PERP",1284.0),
 ("anth","THE CRYPTOGRAPHY BAN","ONE AI LAB SAYS NO MORE CODE-BREAKING","ANTH_A",1380.0),
 ("math","THE BAN ON MATH","DO YOU HAVE TO WORK AT THE LAB NOW?","ANTH_A",1650.0),
 ("kyc","OPEN MODELS","A BILL TO KYC THE DOWNLOAD","ANTH_A",1738.0),
 ("next","WHAT'S NEXT?","FIRST MATH. THEN MEDICINE?","ANTH_B",1812.0),
 ("open","OPEN LABS","CAN THE OPEN MODELS KEEP UP?","ANTH_B",1884.0),
 ("spell","SPELLBREAKER","REFUSALS: 89% DOWN TO 1.6%","SPELL",2064.0),
 ("torn","TORNADO CASH","IS THE PRIVACY CURVE NEXT?","TORN_A",2213.0),
 ("food","PET PEEVE","AI FOOD PHOTOS ON THE MENU","FOOD",3688.0),
 ("l2","BITCOIN'S LAYER 2S","WHAT SURVIVES THE UPGRADE?","L2_A",2388.0),
 ("spark","SPARK AND ARK","\"POTENTIALLY TOTALLY BROKEN\"","L2_A",2542.0),
 ("fees","BLOCK SPACE","60× BIGGER SIGNATURES, SAME SIZE BLOCKS","L2_B",2752.0),
 ("thresh","THRESHOLD SIGNATURES","FROST, GONE. GG20, GONE.","L2_B",2869.0),
 ("curve","CONTRARIAN CORNER","JUST USE A BIGGER CURVE","L2_B",2996.0),
 ("nsa","TRUST THE NSA?","NOBODY WILL SAY WHAT ACTUALLY BROKE","NSA_A",3254.0),
 ("trip","THE TRIPWIRE","IF THE 512-BIT CURVE BREAKS, IT SHUTS OFF","TRIP_A",3434.0)]
ST = [("coldopen","EPISODE 27","In this pod…","COLD_A1",None,6,"st"),
 ("tease","PERP OF FORTUNE","the flip settles in the last 30 seconds","COLD_D",None,2.8,"st"),
 ("asked","AS REQUESTED","a waterwheel-powered data center","GEMINI",None,7,"st"),
 ("size","SIGNATURE SIZE","6 to 7 KB, about 60× today's","B2",283.0,7,"st2"),
 ("cost","TYLER'S GUESS","eight figures to crack one key","B3",655.0,7,"st2"),
 ("ferrari","CHRIS","\"a Ferrari designed by a committee\"","B4B",1158.0,6,"st2"),
 ("dog","TYLER","\"I'm not betting on my dog to win a Fields Medal\"","ANTH_A",1682.0,7,"st2"),
 ("fix","CORRECTION","a 512-bit curve keeps Spark alive, for now","TRIP_A",3412.0,8,"st2"),
 ("gone","CHRIS","\"one day you just wake up and your money's gone\"","TRIP_B",3558.0,6,"st2")]
brand = {"show":"UNDERPOD","show_main":"UNDERPOD","accent":[255,210,74],"source":f"{W}/src/jackson_720.mp4",
 "title_card":{"bg_frame":600,"line":"EPISODE 27   ·   Bitcoin Changes the Locks","dur":4.5},
 "end_card":{"bg_frame":4020,"kicker":"NEXT WEEK ON","lines":["Perp of Fortune  ·  Two wins in a row. Can it last?","Not financial advice. Our opinions are ours, not our employers'."],"cta":"LIKE  +  SUBSCRIBE","dur":7},
 "lower_thirds":[{"name":n,"kicker":k,"title":t} for n,k,t,_,_ in LT],
 "stats":[{"name":n,"kicker":k,"main":m} for n,k,m,*_ in ST],
 "thumbnail":{"text":os.environ.get("THUMB_TEXT","THE FIX BREAKS THE L2s"),"out":"/Users/jcook/Personal/permanent-underpod/media/ep27/ep27-thumbnail.png",
  "faces":[{"track":"chris","t":float(os.environ.get("THUMB_C",3559)),"cx":640,"top":60,"h":660},
           {"track":"jackson","t":float(os.environ.get("THUMB_J",3150.5)),"cx":240,"top":130,"h":590},
           {"track":"tyler","t":float(os.environ.get("THUMB_T",3152)),"cx":1040,"top":140,"h":580}]}}
json.dump(brand, open(f"{EP}/brand.json","w"), indent=1, ensure_ascii=False)
def hard(i, m0, m1, mute=(), **k):
    return {"id":i,"m0":m0,"m1":m1,"hard_m0":True,"hard_m1":True,"mute":[list(x) for x in mute]} | k
BITE_C = (3864.25, 3871.33)
blocks = [hard("COLD_A1",2866.95,2875.1,[("jackson",2866.0,2867.6)]),
 hard("COLD_A1B",2878.55,2881.4),
 hard("COLD_A2",2889.95,2897.3,[("chris",2896.4,2897.5)]),
 hard("COLD_C",2018.6,2024.71),
 hard("COLD_B",1677.1,1685.0,[("chris",1677.0,1685.2),("jackson",1677.0,1685.2)]),
 hard("COLD_D",3155.1,3159.25,[("jackson",3150.0,3159.4)]),
 {"id":"CARD_TITLE","card":"card_title.mov"},
 {"id":"INTRO","m0":1.9,"m1":45.1,"hard_m1":True},
 {"id":"INTRO_B","m0":48.0,"m1":70.6,"hard_m0":True},
 {"id":"BITE1_J","insert":INS % "stock_j","attr":"Jackson"},
 {"id":"BITE1_C","insert":INS % "chris_new","attr":"Chris"},
 {"id":"BITE1_T","insert":INS % "stock_t","attr":"Tyler"},
 {"id":"B1","m0":74.4,"m1":123.86},
 {"id":"B2","m0":151.3,"m1":436.42,"hard_m1":True},
 {"id":"B3","m0":497.3,"m1":666.98},
 {"id":"B4A","m0":726.5,"m1":902.65,"hard_m0":True,"hard_m1":True,"mute":[["chris",725.0,727.2],["chris",901.4,902.8]]},
 {"id":"B4B","m0":943.0,"m1":1170.2},
 {"id":"ETH_B","m0":1233.15,"m1":1253.3},
 {"id":"PERP","m0":1277.5,"m1":1370.68,"hard_m0":True,"mute":[["chris",1270.0,1278.95]]},
 {"id":"ANTH_A","m0":1370.68,"m1":1768.3},
 {"id":"TOR_A","m0":3914.81,"m1":3920.03},
 {"id":"TOR_B","m0":3979.9,"m1":4005.7,"hard_m0":True,"mute":[["chris",3979.6,3983.3]]},
 {"id":"ANTH_B","m0":1806.0,"m1":2057.08,"hard_m1":True},
 {"id":"GEMINI","insert":INS % "gemini","attr":"Gemini video"},
 {"id":"SPELL","m0":2058.55,"m1":2140.8,"hard_m0":True},
 {"id":"TORN_A","m0":2200.4,"m1":2320.68},
 {"id":"FOOD","m0":3680.3,"m1":3829.45,"mute":[["tyler",3680.4,3681.6]]},
 {"id":"L2_A","m0":2385.2,"m1":2708.97},
 {"id":"L2_B","m0":2734.86,"m1":3251.35,"hard_m1":True},
 {"id":"TRIP_A","m0":3396.93,"m1":3526.98,"hard_m0":True},
 {"id":"TRIP_B","m0":3551.1,"m1":3575.78,"hard_m0":True,"mute":[["tyler",3527.0,3554.8]]},
 {"id":"TRIP_C","m0":3637.7,"m1":3680.3,"hard_m0":True,"mute":[["tyler",3630.0,3638.5]]},
 {"id":"NSA_A","m0":3251.95,"m1":3297.85,"hard_m0":True,"mute":[["chris",3251.3,3253.55]]},
 {"id":"NSA_B","m0":3318.85,"m1":3395.6,"hard_m0":True,"hard_m1":True,"mute":[["jackson",3297.8,3319.8]]},
 hard("PERPFIN",3838.35,3849.0),
 {"id":"OUTRO","m0":4005.7,"m1":4034.9},
 {"id":"BITE2_J","insert":INS % "stock_j","attr":"Jackson"},
 {"id":"BITE2_S","insert":INS % "stock_c","attr":"Chris"},
 {"id":"BITE2_C","insert":INS % "chris_new","attr":"Chris"},
 {"id":"BITE2_T","insert":INS % "tyler_new","attr":"Tyler"},
 {"id":"CARD_END","card":"card_end.mov"}]
B = {b["id"]: b for b in blocks}
CROP = [452,215,966,150]; FULL = [928,522,495,125]
def corner(b, a=None, z=None, anchor=ANCHOR):
    return {"file":SC,"block":b,"m0":a or B[b]["m0"],"m1":z or B[b]["m1"],"anchor":anchor,"mode":"corner","crop":CROP}
def full(b, a, z):
    return {"file":SC,"block":b,"m0":a,"m1":z,"anchor":ANCHOR,"mode":"full","crop":FULL}
def fake(b, screen_t):
    return corner(b, anchor=B[b]["m0"] - screen_t)
pips = [full("PERP",1324.3,1332.0), corner("PERP",1332.0), corner("ANTH_A"),
 fake("TOR_A",1768.3-ANCHOR), fake("TOR_B",1768.3-ANCHOR+5.22),
 corner("ANTH_B"), corner("SPELL"), corner("TORN_A"),
 fake("FOOD",2320.68-ANCHOR), corner("L2_A"),
 corner("L2_B",None,3143.0), full("L2_B",3143.0,3151.0), corner("L2_B",3151.0),
 fake("TRIP_A",3251.35-ANCHOR), fake("TRIP_B",3251.35-ANCHOR+130), fake("TRIP_C",3251.35-ANCHOR+155),
 fake("NSA_A",3251.35-ANCHOR+198), fake("NSA_B",3251.35-ANCHOR+244),
 full("PERPFIN",3838.6,3846.0), corner("PERPFIN",3846.0), corner("OUTRO",None,4033.0)]
ov = [{"name":"st_coldopen","block":"COLD_A1","rel":0.0,"dur":6,"kind":"st"},
      {"name":"st_tease","block":"COLD_D","rel":0.1,"dur":3.8,"kind":"st"},
      {"name":"st_asked","block":"GEMINI","rel":1.0,"dur":7,"kind":"st"}]
for n,k,t,b,m in LT: ov.append({"name":f"lt_{n}","block":b,"m":m,"dur":6,"kind":"lt"})
for n,k,mn,b,m,d,kind in ST[3:]: ov.append({"name":f"st_{n}","block":b,"m":m,"dur":d,"kind":kind})
solo = lambda b, p: {"m0":B[b]["m0"],"m1":B[b]["m1"],"type":"solo","people":[p]}
force = [solo("COLD_A1","chris"), solo("COLD_A1B","chris"), {"m0":2889.95,"m1":2894.3,"type":"solo","people":["chris"]},
         {"m0":2894.3,"m1":2897.3,"type":"solo","people":["tyler"]},
         solo("COLD_C","jackson"), solo("COLD_B","tyler"), solo("COLD_D","chris"),
         {"m0":1.9,"m1":10.0,"type":"solo","people":["jackson"]},
         solo("TOR_A","jackson"), {"m0":3551.1,"m1":3562.0,"type":"solo","people":["chris"]},
         {"m0":4027.0,"m1":4034.9,"type":"trio"}]
plan = {"blocks":blocks,
 "protect":[[2866.95,2897.4],[2018.6,2024.71],[1677.1,1685.0],[3155.1,3159.25],[1.9,16.0],[3864.25,3871.33],[3887.3,3895.8],[3838.35,3849.0],[4026.0,4035.0]],
 "force_shots":force,
 "face_cx":{"jackson":700,"chris":585,"tyler":805},"panel_order":["jackson","chris","tyler"],
 "params":{"idle_gain":0.12,"group_thresh":0.25,"group_hold":1.0,"react_thresh":0.6,"min_shot":3.0,"gain_target":0.022,"dead_air_min":1.2,"dead_air_keep":0.4,"dead_air_net":0.6},
 "gain_spans":{"jackson":[[26,68],[729,766],[1373,1426],[3688,3700]],"chris":[[506,523],[906,944],[1000,1035],[1442,1480]],"tyler":[[76,123],[160,220],[2440,2475],[2996,3030]]},
 "pips":pips,"overlays":ov,
 "sheet":[{"label":"Cold open","block":"COLD_A1"},{"label":"Title","block":"CARD_TITLE"},
  {"label":"Bitcoin's post-quantum plan: nine devs, end of January","block":"INTRO"},
  {"label":"The new output type","block":"B1"},
  {"label":"Two ways to sign: hash-based or a 512-bit curve","block":"B2","m":222.0},
  {"label":"The fight over keeping the old curve","block":"B2","m":347.0},
  {"label":"How long would it take to move every coin?","block":"B3","m":505.0},
  {"label":"Would Satoshi's coins hit the market all at once?","block":"B4A"},
  {"label":"Why is nobody talking about lattices?","block":"B4A","m":811.0},
  {"label":"Ethereum has three curves to replace","block":"B4B"},
  {"label":"Perp of Fortune: short ETH 25×, Bitcoin down","block":"PERP"},
  {"label":"One AI lab bans code-breaking research","block":"ANTH_A"},
  {"label":"The ban on math","block":"ANTH_A","m":1529.0},
  {"label":"A bill to KYC open-model downloads, and torrents","block":"ANTH_A","m":1725.0},
  {"label":"First math, then medicine?","block":"ANTH_B"},
  {"label":"Can the open labs keep up?","block":"ANTH_B","m":1881.0},
  {"label":"The waterwheel-powered data center","block":"ANTH_B","m":2019.0},
  {"label":"Spellbreaker: refusals from 89% to 1.6%","block":"SPELL"},
  {"label":"Is Tornado Cash's curve next?","block":"TORN_A"},
  {"label":"Pet peeve: AI food photos on menus","block":"FOOD"},
  {"label":"What the upgrade does to Bitcoin's layer 2s","block":"L2_A"},
  {"label":"Spark and Ark","block":"L2_A","m":2540.0},
  {"label":"Bigger signatures and the fee market","block":"L2_B"},
  {"label":"Every threshold signature scheme breaks too","block":"L2_B","m":2867.0},
  {"label":"Contrarian corner: just use a bigger curve","block":"L2_B","m":2994.0},
  {"label":"The Bitcoin flip settles","block":"L2_B","m":3137.0},
  {"label":"Tyler's correction and the tripwire","block":"TRIP_A"},
  {"label":"Can you trust the NSA?","block":"NSA_A"},
  {"label":"Perp final","block":"PERPFIN"},
  {"label":"Like and subscribe","block":"BITE2_J"},
  {"label":"End card","block":"CARD_END"}]}
json.dump(plan, open(f"{EP}/remote_plan.json","w"), indent=1, ensure_ascii=False)
R = {"out":"/Users/jcook/Personal/permanent-underpod/media/ep27/Underpod - Ep 27 (Final Cut).mp4",
 "chain":"highpass=f=80,afftdn=nr=14:nf=-50:tn=1,volume=8dB,adynamicequalizer=dfrequency=6800:dqfactor=2.5:tfrequency=6800:tqfactor=2.5:mode=cutabove:threshold=0.01:ratio=4:range=8:attack=2:release=40,acompressor=threshold=-20dB:ratio=3:attack=15:release=250:knee=6,treble=f=9500:width_type=q:w=0.8:g=1.5,loudnorm=I=-16:TP=-1.5:LRA=5",
 "target_lufs":-11.8,"limit":0.7,
 "logo":{"file":"logo.png","width":170,"alpha":0.8,"hide_during":["CARD_TITLE","CARD_END","BITE1_J","BITE1_C","BITE1_T","BITE2_J","BITE2_S","BITE2_C","BITE2_T","GEMINI"]},"sfx":[],"anim":[]}
if not os.path.exists(f"{EP}/render.json"):
    json.dump(R, open(f"{EP}/render.json","w"), indent=1)
