import posix
name, = posix.listdir('/input')
count = int(open('/input/' + name).readline()[2:])
rows = """2143 5.7 16 103 25e7 -64.26 52.96 7.783 -13e3
21435 3.58 3.98 485 1e3 8e7 8.44 7.5 -1110 442 1e4
214356 5.4 5.5 270 1e3 4e3 6e8 1.4 1.5 41 -840 -88 -1e6
3172564 4 7.53 7.57 3690 3e6 1e9 2e13 -8.8611 -2.066 -1.983 -10.7 1e3 1e5 1e7
31725684 1.6 1.62 1.66 13 4e3 8e3 48e8 5e9 -13.4 6 -12 -50 925 -9470 6e7 -4e7
317482695 1 3 8 124 464 4e3 4070 289e8 29e9 -236 229 -271 656 -2140 -7280 8 1e6 -1e8
13457a2869 7 10 6e3 2e4 2e6 23e5 5e6 54e6 2e11 229e9 4.2 1.39 3.8 12.6 160 -585 1170 -164 -17e3 1e5""".splitlines()
if 3 < count < 11:
 code, *vals = rows[count - 4].split()
 perm = [int(ch, 16) for ch in code]
 nums = [*map(float, vals)]
 pos, vel = nums[:count], nums[count:]
 while 1:
  dt, hit = 1e99, -2
  if vel[0] < 0: dt, hit = -pos[0] / vel[0], -1
  for idx in range(count - 1):
   dv = vel[idx] - vel[idx + 1]
   if dv > 0 and (cand := (pos[idx + 1] - pos[idx]) / dv) < dt: dt, hit = cand, idx
  if hit < -1: break
  pos = [pos[idx] + vel[idx] * dt for idx in range(count)]
  if hit < 0: vel[0], pos[0] = -vel[0], 0
  else:
   m0, m1 = perm[hit], perm[hit + 1]
   cm = 2 * (m0 * vel[hit] + m1 * vel[hit + 1]) / (m0 + m1)
   vel[hit], vel[hit + 1] = cm - vel[hit], cm - vel[hit + 1]
   pos[hit] = pos[hit + 1] = (pos[hit] + pos[hit + 1]) / 2
 pad = .2 * max(pos) / max(map(abs, vel))
 pos = [pos[idx] + vel[idx] * pad for idx in range(count)]
 sx, sv = 1e15 / max(pos), 1e15 / max(map(abs, vel))
 pos, vel = [max(1, round(z * sx)) for z in pos], [round(-z * sv) for z in vel]
else:
 perm = sorted(range(1, count + 1), key=lambda k: k ^ 1)
 base = 20 if count == 11 else 14
 pos, vel = [base ** idx for idx in range(count)], [-(base - 1) ** idx for idx in range(count)]
open('/output/' + name[:-2] + 'out', 'w').write(f'{{"order":{perm},"pos":{pos},"vel":{vel}}}')
