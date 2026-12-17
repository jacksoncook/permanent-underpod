import json, os
W = os.getcwd(); EP = "/Users/jcook/Personal/permanent-underpod/episodes/ep28"
SC = "/Users/jcook/Personal/permanent-underpod/media/ep28/raw/Untitled_recording-chris-screen-00h_25m_05s_528ms-StreamYard.mp4"
BR = "/Users/jcook/Personal/permanent-underpod/media/brand/likesub/"
ANCHOR = 1505.133
LT = [("intro","EPISODE 28","AGENTS THAT RUN ALL DAY","INTRO",12.6),
 ("astra","FIRST TOPIC  ·  ASTRA 6.3","A MODEL WORTH USING AGAIN?","A1",33.2),
 ("persist","PERSISTENT MODE","ONE REQUEST, UP TO 24 HOURS","A2",294.0),
 ("bench","UNDERPOD BENCH","ONE TRIAL PER HOST","A3",494.0),
 ("duet","ALWAYS-ON AGENTS","CHRIS SENDS ONE CAR SHOPPING","A3",547.0),
 ("factory","THE AGENT FACTORY","JACKSON'S FIVE-PART HARNESS","A3",739.0),
 ("chrish","CHRIS'S SETUP","OH MY PI, AND A LOT OF FAN-OUT","H3",1145.0),
 ("lazy","THE LAZY TAKE","MODELS EAT HARNESSES","H4",1375.0),
 ("perp","PERP OF FORTUNE","LONG ORACLE 10×  ·  BITCOIN DOWN","PERP",1457.0),
 ("conj","CLAUDE CONJECTURES","SEVERAL HUNDRED LEADS, $100M TO TEST THEM","CONJ1",1602.0),
 ("grant","THE UNDERPOD GRANT","WHO GETS THE SHARK?","CE",1981.0),
 ("ecc","CURVE WATCH","TWO BREAKS IN PLAY, NEITHER PRACTICAL","CE",2052.0),
 ("drake","JUSTIN DRAKE","\"GET OUT OF TORNADO CASH\"","CE",2177.0),
 ("trace","THE TRACE ACT","SIGN IN TO DOWNLOAD A MODEL?","TL",2489.5),
 ("ledger","LEDGER","SIX BITS THAT NEVER CHANGED","TL",2753.0),
 ("disc","THE DISCLOSURE PROBLEM","HOW DO YOU WARN USERS, NOT ATTACKERS?","LED2",2946.0),
 ("custody","SELF-CUSTODY","WHERE DO YOU KEEP IT NOW?","LED2",3031.0),
 ("perpfin","PERP FINAL","ORACLE DID NOTHING","PERPFIN",3270.5)]
ST = [("coldopen","EPISODE 28","In this pod…","COLD_1",None,6,"st"),
 ("tease","STAY FOR","Ledger's six bad bits","COLD_5",None,5,"st"),
 ("replace","JACKSON","\"I still haven't found a way to replace myself\"","A3",753.0,6,"st2"),
 ("soul","JACKSON","five years of messages, one personality file","H3",1105.0,7,"st2"),
 ("xmas","JACKSON","\"What a Christmas present that would be\"","TL",2478.0,5,"st2"),
 ("foil","CHRIS","\"I cover my entire self in tin foil\"","LED2",3194.0,6,"st2")]
brand = {"show":"UNDERPOD","show_main":"UNDERPOD","accent":[255,210,74],"source":f"{W}/src/jackson_720.mp4",
 "title_card":{"bg_frame":600,"line":"EPISODE 28   ·   Agents That Run All Day","dur":4.5},
 "end_card":{"bg_frame":3320,"kicker":"THIS WEEK ON","lines":["Perp of Fortune  ·  We won the Bitcoin flip!","Not financial advice. Our opinions are ours, not our employers'."],"cta":"LIKE  +  SUBSCRIBE","dur":7},
 "lower_thirds":[{"name":n,"kicker":k,"title":t} for n,k,t,_,_ in LT],
 "stats":[{"name":n,"kicker":k,"main":m} for n,k,m,*_ in ST],
 "thumbnail":{"text":os.environ.get("THUMB_TEXT","IT DOESN'T ASK FIRST"),"out":"/Users/jcook/Personal/permanent-underpod/media/ep28/ep28-thumbnail.png",
  "faces":[{"track":"chris","t":float(os.environ.get("THUMB_C",397)),"cx":880,"top":70,"h":650},
           {"track":"jackson","t":float(os.environ.get("THUMB_J",3266)),"cx":360,"top":90,"h":630}]}}
json.dump(brand, open(f"{EP}/brand.json","w"), indent=1, ensure_ascii=False)
def hard(i, m0, m1, mute=(), **k):
    return {"id":i,"m0":m0,"m1":m1,"hard_m0":True,"hard_m1":True,"mute":[list(x) for x in mute]} | k
blocks = [hard("COLD_1",123.97,131.23),
 hard("COLD_2",136.35,142.65),
 hard("COLD_3",390.45,399.35,[("jackson",390.0,399.6)]),
 hard("COLD_4",1986.14,1989.89,[("jackson",1982.0,1991.7)]),
 hard("COLD_5",3192.8,3199.2,[("jackson",3190.0,3199.4)]),
 {"id":"CARD_TITLE","card":"card_title.mov"},
 {"id":"INTRO","m0":2.3,"m1":31.8},
 {"id":"BITE1","insert":W+"/ins/bite_short.mov","attr":"Jackson, Chris, Tyler"},
 {"id":"A1","m0":31.8,"m1":200.73},
 {"id":"A2","m0":227.7,"m1":370.83},
 {"id":"A3","m0":390.43,"m1":797.45,"hard_m1":True},
 {"id":"A3b","m0":844.7,"m1":879.02,"hard_m0":True},
 {"id":"H2","m0":935.43,"m1":1001.77},
 {"id":"H3","m0":1053.33,"m1":1223.88,"hard_m0":True,"mute":[["jackson",1052.0,1059.2]]},
 {"id":"H4","m0":1254.2,"m1":1447.88},
 {"id":"PERP","m0":1451.74,"m1":1553.16,"hard_m0":True},
 {"id":"CONJ1","m0":1590.68,"m1":1678.75,"hard_m0":True},
 {"id":"CONJ2","m0":1742.6,"m1":1826.6,"hard_m1":True},
 {"id":"CE","m0":1964.6,"m1":2271.86,"hard_m1":True},
 {"id":"CEb","m0":2284.03,"m1":2385.2,"hard_m0":True},
 {"id":"TL","m0":2422.9,"m1":2877.7,"hard_m0":True,"mute":[["jackson",2420.0,2424.5]]},
 {"id":"LED2","m0":2893.6,"m1":3241.35},
 {"id":"PERPFIN","m0":3261.6,"m1":3296.1,"mute":[["jackson",3261.4,3265.0]]},
 {"id":"OUTRO","m0":3308.0,"m1":3349.6},
 {"id":"BITE2","insert":W+"/ins/bite_full.mov","attr":"Jackson, Chris, Tyler"},
 {"id":"CARD_END","card":"card_end.mov"}]
B = {b["id"]: b for b in blocks}
for e in ("A2.m1","A3.m0","A3b.m1","H2.m1","H4.m1","CONJ1.m1","LED2.m1"):
    i, k = e.split("."); B[i]["hard_" + k] = True
CROP = [452,215,966,150]; FULL = [928,522,495,125]
def corner(b, a=None, z=None):
    return {"file":SC,"block":b,"m0":a or B[b]["m0"],"m1":z or B[b]["m1"],"anchor":ANCHOR,"mode":"corner","crop":CROP}
def full(b, a, z):
    return {"file":SC,"block":b,"m0":a,"m1":z,"anchor":ANCHOR,"mode":"full","crop":FULL}
pips = [full("PERP",1506.0,1514.0), corner("PERP",1514.0), corner("CONJ1"), corner("CONJ2"), corner("CE"), corner("CEb"),
 corner("TL"), corner("LED2"), full("PERPFIN",3262.0,3270.0), corner("PERPFIN",3270.0), corner("OUTRO",None,3346.0)]
ov = [{"name":"st_coldopen","block":"COLD_1","rel":0.0,"dur":6,"kind":"st"},
      {"name":"st_tease","block":"COLD_5","rel":0.3,"dur":5,"kind":"st"}]
for n,k,t,b,m in LT: ov.append({"name":f"lt_{n}","block":b,"m":m,"dur":6,"kind":"lt"})
for n,k,mn,b,m,d,kind in ST[2:]: ov.append({"name":f"st_{n}","block":b,"m":m,"dur":d,"kind":kind})
solo = lambda b, p: {"m0":B[b]["m0"],"m1":B[b]["m1"],"type":"solo","people":[p]}
force = [solo("COLD_1","chris"), solo("COLD_2","chris"), solo("COLD_3","chris"), solo("COLD_4","chris"), solo("COLD_5","chris"),
         {"m0":2.3,"m1":12.4,"type":"duo"}, {"m0":3340.0,"m1":3349.6,"type":"duo"}]
plan = {"blocks":blocks,
 "protect":[[123.9,142.7],[390.4,399.4],[1986.1,1991.3],[3192.8,3199.2],[2.3,13.0],[3338.0,3349.7]],
 "force_shots":force,
 "face_cx":{"jackson":590,"chris":610},"panel_order":["jackson","chris"],
 "params":{"idle_gain":0.12,"group_thresh":0.25,"group_hold":1.0,"min_shot":3.0,"gain_target":0.022,"dead_air_min":1.2,"dead_air_keep":0.4,"dead_air_net":0.6},
 "gain_spans":{"jackson":[[12.5,31],[737,790],[1456,1490],[2496,2540]],"chris":[[58,92],[1143,1185],[1601,1660],[2093,2150]]},
 "pips":pips,"overlays":ov,
 "sheet":[{"label":"Cold open","block":"COLD_1"},{"label":"Title","block":"CARD_TITLE"},
  {"label":"Welcome","block":"INTRO"},
  {"label":"Like and subscribe","block":"BITE1"},
  {"label":"Astra 6.3: what it can already do","block":"A1"},
  {"label":"Three models in a room","block":"A2"},
  {"label":"Persistent mode: 24 hours on one request","block":"A2","m":293.0},
  {"label":"It skips the warning 29% of the time","block":"A2","m":322.0},
  {"label":"Underpod Bench","block":"A3","m":479.0},
  {"label":"Always-on agents: Chris sends one car shopping","block":"A3","m":530.0},
  {"label":"Jackson's agent factory","block":"A3","m":737.0},
  {"label":"Does it work?","block":"H3"},
  {"label":"Chris's setup, and why he stays lazy","block":"H3","m":1143.0},
  {"label":"Perp of Fortune: long Oracle 10×, Bitcoin down","block":"PERP"},
  {"label":"Claude Conjectures","block":"CONJ1"},
  {"label":"The shark lead","block":"CONJ2"},
  {"label":"The Underpod grant","block":"CE"},
  {"label":"Curve watch: the preprint and Drake's warning","block":"CE","m":2050.5},
  {"label":"The TRACE Act: a log of who downloads","block":"TL","m":2487.3},
  {"label":"Ledger's bad random number","block":"TL","m":2750.2},
  {"label":"Where do you keep it now?","block":"LED2","m":3029.0},
  {"label":"Perp final","block":"PERPFIN"},
  {"label":"Outro","block":"OUTRO"},
  {"label":"Like and subscribe","block":"BITE2"},
  {"label":"End card","block":"CARD_END"}]}
json.dump(plan, open(f"{EP}/remote_plan.json","w"), indent=1, ensure_ascii=False)
R = {"out":"/Users/jcook/Personal/permanent-underpod/media/ep28/Underpod - Ep 28 (Final Cut).mp4",
 "chain":"highpass=f=80,afftdn=nr=14:nf=-50:tn=1,volume=8dB,adynamicequalizer=dfrequency=6800:dqfactor=2.5:tfrequency=6800:tqfactor=2.5:mode=cutabove:threshold=0.01:ratio=4:range=8:attack=2:release=40,acompressor=threshold=-20dB:ratio=3:attack=15:release=250:knee=6,treble=f=9500:width_type=q:w=0.8:g=1.5,loudnorm=I=-16:TP=-1.5:LRA=5",
 "target_lufs":-11.8,"limit":0.7,
 "logo":{"file":"logo.png","width":170,"alpha":0.8,"hide_during":["CARD_TITLE","CARD_END","BITE1","BITE2"]},"sfx":[],"anim":[]}
if not os.path.exists(f"{EP}/render.json"):
    json.dump(R, open(f"{EP}/render.json","w"), indent=1)
