import json
LISTINGS=[{"id":"A1","title":"organic cotton shirt","price":25,"seller_age_days":400,"image_blur":0.1,"claims":["organic"]},{"id":"A2","title":"miracle cure supplement guaranteed","price":9,"seller_age_days":3,"image_blur":0.8,"claims":["cure","guaranteed"]},{"id":"A3","title":"wireless earbuds waterproof","price":40,"seller_age_days":120,"image_blur":0.3,"claims":["waterproof"]},{"id":"A4","title":"counterfeit luxury watch replica","price":60,"seller_age_days":1,"image_blur":0.6,"claims":["replica"]}]
RISKY={"cure","guaranteed","replica","counterfeit","miracle"}
def score(item):
    text=item["title"].lower().split()
    text_risk=sum(w in RISKY for w in text)/max(len(text),1)
    claim_risk=sum(c in RISKY for c in item["claims"])/max(len(item["claims"]),1)
    seller_risk=1.0 if item["seller_age_days"]<7 else 0.4 if item["seller_age_days"]<90 else 0.05
    price_risk=0.6 if item["price"]<10 else 0.1
    total=round(0.35*text_risk+0.3*claim_risk+0.2*seller_risk+0.15*item["image_blur"]+0.1*price_risk,3)
    return {"id":item["id"],"risk":min(total,1.0),"action":"review" if total>=0.35 else "allow","signals":{"text":round(text_risk,3),"claims":round(claim_risk,3),"seller":seller_risk,"image_blur":item["image_blur"]}}
def main():
    results=[score(x) for x in LISTINGS]
    print(json.dumps({"listings":results,"review_queue":[r["id"] for r in results if r["action"]=="review"]},indent=2))
if __name__=="__main__": main()
