def read_fasta(path):
  seqs = {}
  name = ""
  f = open(path)
  for line in f:
    line = line.strip()
    if line.startswith(">"):
      name = line[1:].split()[0]
      seqs[name] = ""
    elif name:
      seqs[name] += line.upper()
  f.close()
  return seqs


def cpg_ratio(seq):
    L = len(seq)
    observed = seq.count("CG")
    expected = (seq.count("C") / L) * (seq.count("G") / L) * (L - 1)
    if expected == 0:
      return 0
    else:
      return observed / expected

    
seqs = read_fasta("genes.fa")

ratios = {}
for name in seqs:
  seq = seqs[name]
  ratios[name] = cpg_ratio(seq)


islands = []
for name in ratios:
  if ratios[name] > 0.6:
    islands.append(name)


islands = sorted(islands, key=ratios.get, reverse = True)

print("Имя\tОтношение")
for name in ratios:
  print(f"{name}\t{ratios[name]:.2f}")

print("\nCpG-островки:")
for name in islands:
  print(name)