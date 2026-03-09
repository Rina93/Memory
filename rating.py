import csv


def write(data):
    with open('score.csv', 'w', newline='') as csvfile:
        fieldnames = ['name', 'score', 'game']
        writer = csv.DictWriter(csvfile, fieldnames=fieldnames)

        writer.writeheader()
        for d in data:
            writer.writerow(d)


def read():
    data = []
    with open('score.csv', newline='') as csvfile:
         reader = csv.DictReader(csvfile)
         for row in reader:
            data.append(row)
    return data
