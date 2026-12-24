from scout.engine import audit
blue=["Aatrox","Sejuani","Ahri","Jinx","Thresh"]; red=["Renekton","Vi","Orianna","Ashe","Lulu"]
print("DraftForge LoL scouting (synthetic sample data)")
print("Blue:",blue); print("Red:",red)
print(audit(blue,red,bans=["Vi"],used=[]))
