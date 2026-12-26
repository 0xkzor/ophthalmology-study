"""Printed page <-> PDF page. Measured 2026-12-26 from the numbers printed on the pages (608 of 660 read by program)."""
RUNS=[(15,31,12),(32,32,11),(33,65,10),(66,66,9),(67,443,8),(444,468,7),(469,493,6),(494,494,5),(495,625,4),(626,660,3)]  # pdf from, pdf to, pdf - printed
def printed(pdf):
    for a,b,o in RUNS:
        if a<=pdf<=b:return pdf-o
    return None                      # 1-14: cover, competency contents (roman numbers), Section I title
if __name__=='__main__':
    seen=[printed(p) for p in range(15,661)];print('printed',seen[0],'to',seen[-1],'| never scanned:',[x for x in range(3,seen[-1]+1) if x not in seen],'| double:',len(seen)-len(set(seen)))
