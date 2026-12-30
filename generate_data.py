import csv,random,datetime as dt
random.seed(7)
# sku,nama,rack,berat_unit_kg,tara,permintaan/hari,lead,SS,stok_awal,qty_pesan
M=[("SKU001","Beras Premium 5kg","R01",5.0,2.0,20,3,30,200,200),
("SKU002","Minyak Goreng 1L","R02",0.92,1.5,35,2,40,300,300),
("SKU003","Gula Pasir 1kg","R03",1.0,1.5,30,2,35,250,250),
("SKU004","Tepung Terigu 1kg","R04",1.0,1.5,18,3,25,180,180),
("SKU005","Mi Instan (dus)","R05",3.4,2.0,12,3,15,110,120),
("SKU006","Kopi Sachet (renceng)","R06",0.25,0.8,25,4,30,220,220),
("SKU007","Teh Celup (kotak)","R07",0.06,0.8,15,4,20,150,150),
("SKU008","Susu Kental Manis","R08",0.37,1.0,22,3,30,180,200)]
rows=[];final=[]
for s,n,r,w,tara,d,lt,ss,stok,q in M:
    rop=d*lt+ss; due=None
    for i in range(30):
        day=dt.date(2026,11,1)+dt.timedelta(i)
        def add(h,ev,ch):
            st="Critical" if stok<=ss else "Reorder" if stok<=rop else "Safe"
            rows.append([f"{day} {h:02d}:{random.randint(0,59):02d}:00",s,n,r,ev,ch,round(tara+stok*w,2),stok,rop,ss,st])
        if due==i:
            stok+=q;due=None;add(8,"RESTOCK",q)
        for h in (10,14,17):
            out=min(stok,max(0,round(random.gauss(d/3,d/12))))
            stok-=out;add(h,"SALE",-out)
        if stok<=rop and due is None: due=i+lt+(1 if random.random()<.2 else 0)
    final.append((s,stok,rows[-1][-1]))
rows.sort()
import os
o=os.path.join(os.path.dirname(__file__),"..","data","")
with open(o+"log_smart_shelf_dummy.csv","w",newline="") as f:
    c=csv.writer(f);c.writerow("Timestamp,SKU,Nama_Produk,Rack_ID,Event_Type,Qty_Change,Weight_kg,Count,ROP,Safety_Stock,Status".split(","));c.writerows(rows)
with open(o+"master_sku.csv","w",newline="") as f:
    c=csv.writer(f);c.writerow("SKU,Nama_Produk,Rack_ID,Berat_Unit_kg,Tara_kg,Permintaan_Harian,Lead_Time_Hari,Safety_Stock,ROP,Qty_Pesan".split(","))
    for s,n,r,w,tara,d,lt,ss,stok,q in M:c.writerow([s,n,r,w,tara,d,lt,ss,d*lt+ss,q])
print(len(rows),final)
