file = 'data/log_ocr/training.log'

with open(file, 'r') as f:
    lines = f.readlines()
    care_lines = []
    for line in lines:
        if line.startswith("Compute"):
            line = line.split()[-1]
            line = line[:-1]
            line = line.split('/')[-1]
            line = line.split(".")[0]
            if line not in care_lines:
                print(line)
                care_lines.append(line)


    