import csv, random, datetime
random.seed(42)
cities=["Cairo","Giza","Alexandria","Mansoura","Tanta"]
products=[("Keyboard",450),("Mouse",250),("Headset",900),("USB Hub",350),("Webcam",1200),("Monitor",4800)]
names=["Ahmed","Mona","Karim","Sara","Omar","Nour","Youssef","Salma","Hany","Dina","Tarek","Laila"]
rows=[]
for i in range(500):
    p,price=random.choices(products,weights=[25,30,15,15,10,5])[0]
    d=datetime.date(2026,1,1)+datetime.timedelta(days=random.randrange(0,181))
    rows.append({"order_id":1001+i,"order_date":d.isoformat(),"customer":random.choice(names),"city":random.choices(cities,weights=[40,22,18,12,8])[0],
                 "product":p,"quantity":str(random.randint(1,5)),"unit_price":str(price)})
idx=list(range(500)); random.shuffle(idx); it=iter(idx)
take=lambda n:[next(it) for _ in range(n)]
for k in take(30): c=rows[k]["city"]; rows[k]["city"]=random.choice([c.lower(),c.upper(),"  "+c,c+"  ",c.lower()+" "])
for k in take(15): rows[k]["city"]=""
for k in take(12): rows[k]["quantity"]=""
for k,v in zip(take(8),["0","0","0","-1","-1","-2","-2","-3"]): rows[k]["quantity"]=v
w=[k for k in range(500) if rows[k]["product"] in("Webcam","Monitor") and rows[k]["quantity"] not in("","0") and not rows[k]["quantity"].startswith("-")]
rest=set(it)
comma=[k for k in w if k in rest][:6]
for k in comma: v=int(rows[k]["unit_price"]); rows[k]["unit_price"]=f"{v:,}"
rest=[k for k in rest if k not in comma]; random.shuffle(rest)
for k,v in zip(rest[:5],["2026-13-05","2026-02-30","2026-00-12","not available","31/31/2026"]): rows[k]["order_date"]=v
clean=rest[5:]
exact=[dict(rows[k]) for k in clean[:20]]
near=[]
for k in [k for k in clean[20:] if rows[k]["city"] in cities][:3]:
    d=dict(rows[k]); d["city"]=d["city"].lower()+" "; near.append(d)
out=rows[:]
for d in exact+near: out.insert(random.randrange(len(out)+1),d)
with open("data/sales_raw.csv","w",newline="",encoding="utf-8") as f:
    wr=csv.DictWriter(f,fieldnames=list(rows[0])); wr.writeheader(); wr.writerows(out)
print(len(out),len(comma))
