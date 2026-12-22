# An empty desk mug at 3 PM presents its evidence and its threat.
import os

LINE = '3:07 p.m. Empty since 11:40, unwashed since Tuesday, parked on your signed contract. Refill me, or my brown ring co-signs page one.'

os.makedirs('/output', exist_ok=True)
with open('/output/entry.txt', 'w', encoding='utf-8') as handle:
    handle.write(LINE + '\n')
