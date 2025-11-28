import csv

def export_history(messages, filename="history.csv"):
    with open(filename, "w", newline="", encoding="utf-8") as csvfile:
        writer = csv.writer(csvfile)
        writer.writerow(["Sender", "Content", "Created At"])
        for msg in messages:
            writer.writerow([msg['sender'], msg['content'], msg['created_at']])
