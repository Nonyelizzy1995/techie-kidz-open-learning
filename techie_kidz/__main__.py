import argparse
from .activities import counting_activity, sorting_activity, chart_activity

def main():
    p=argparse.ArgumentParser(description="Make a printable Techie Kidz worksheet")
    p.add_argument("activity", choices=["count","sort","chart"])
    p.add_argument("--max", type=int, default=5)
    p.add_argument("--out", default="worksheet.html")
    a=p.parse_args()
    html={"count":lambda:counting_activity(a.max),"sort":sorting_activity,"chart":chart_activity}[a.activity]()
    open(a.out,"w",encoding="utf-8").write(html)
    print(f"Wrote {a.out}")

if __name__=="__main__": main()
