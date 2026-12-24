"""DraftForge: LoL macro scouting & Fearless Draft organizer (synthetic data)."""
from collections import Counter
CHAMPS={"Ahri":("mid","AP","pick"),"Sejuani":("jungle","AP","engage"),"Jinx":("adc","AD","scaling"),"Thresh":("support","AP","pick"),"Aatrox":("top","AD","bruiser"),"Orianna":("mid","AP","teamfight"),"Vi":("jungle","AD","engage"),"Ashe":("adc","AD","utility"),"Renekton":("top","AD","bruiser"),"Lulu":("support","AP","enchanter")}
COUNTERS={("Ahri","Orianna"):2,("Sejuani","Vi"):1,("Jinx","Ashe"):1,("Aatrox","Renekton"):-1}
def validate_draft(picks,bans,used_fearless=()):
    errs=[]
    if len(picks)!=5: errs.append("need 5 picks")
    roles=[CHAMPS[p][0] for p in picks if p in CHAMPS]
    if len(set(roles))!=len(roles): errs.append("duplicate role")
    if set(picks)&set(bans): errs.append("pick banned")
    if set(picks)&set(used_fearless): errs.append("fearless reuse")
    if any(p not in CHAMPS for p in picks): errs.append("unknown champion")
    return errs
def score_matchup(blue,red):
    s=0; reasons=[]
    for b in blue:
        for r in red:
            v=COUNTERS.get((b,r),0)
            if v: s+=v; reasons.append(f"{b} vs {r}: {v:+d}")
    dmg=Counter(CHAMPS[p][1] for p in blue if p in CHAMPS)
    if dmg.get("AP",0)>=2 and dmg.get("AD",0)>=2: s+=2; reasons.append("balanced AP/AD +2")
    styles=Counter(CHAMPS[p][2] for p in blue if p in CHAMPS)
    if styles.get("engage",0)>=1 and styles.get("scaling",0)>=1: s+=2; reasons.append("engage+scaling combo +2")
    return s,reasons
def recommend(blue,red,bans,used=()):
    taken=set(blue+red+bans+list(used)); roles={CHAMPS[p][0] for p in blue}
    cands=[c for c in CHAMPS if c not in taken and CHAMPS[c][0] not in roles]
    ranked=sorted(cands,key=lambda c:score_matchup(blue+[c],red)[0],reverse=True)
    return ranked[:3]
def audit(blue,red,bans,used=()):
    e=validate_draft(blue,bans,used); s,r=score_matchup(blue,red)
    return {"errors":e,"score":s,"reasons":r,"recommendations":recommend(blue,red,bans,used)}
