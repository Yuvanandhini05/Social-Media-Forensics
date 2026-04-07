# SOCIAL MEDIA FORENSICS TOOL (FINAL WORKING VERSION)

# -------------------------------
# STEP 1 & 2: Simulated Data
# -------------------------------
data = [
    {"user": "user1", "text": "This is a normal post", "time": "10:00"},
    {"user": "user2", "text": "Click this link for free money", "time": "10:05"},
    {"user": "user3", "text": "Cyber attack happening now", "time": "10:10"},
    {"user": "user1", "text": "Another normal message", "time": "10:15"},
    {"user": "bot123", "text": "Hack this account now", "time": "10:20"},
    {"user": "bot123", "text": "Hack this account now", "time": "10:21"},
]

print("\n📊 Collected Social Media Data:\n")
for post in data:
    print(post)


# -------------------------------
# STEP 3: Malicious Detection
# -------------------------------
suspicious_words = ["hack", "attack", "free money", "click", "password"]

def detect_malicious(text):
    for word in suspicious_words:
        if word in text.lower():
            return True
    return False

print("\n🚨 Malicious Post Detection:\n")

for post in data:
    if detect_malicious(post["text"]):
        print("⚠️ Malicious:", post)
    else:
        print("✅ Normal:", post)


# -------------------------------
# STEP 4: Bot Detection
# -------------------------------
from collections import Counter

print("\n👤 User Activity Analysis:\n")

users = [post["user"] for post in data]
user_count = Counter(users)

for user, count in user_count.items():
    print(f"{user} posted {count} times")

print("\n⚠️ Suspicious Users:\n")

for user, count in user_count.items():
    if count > 1 or "bot" in user.lower():
        print("⚠️ Suspicious User:", user)


# -------------------------------
# STEP 5: Interaction Graph
# -------------------------------
import networkx as nx
import matplotlib.pyplot as plt

print("\n📈 Generating Interaction Graph...")

G = nx.Graph()

# Add nodes
for post in data:
    G.add_node(post["user"])

# Add edges
for i in range(len(data) - 1):
    user1 = data[i]["user"]
    user2 = data[i + 1]["user"]
    G.add_edge(user1, user2)

nx.draw(G, with_labels=True)
plt.show()


# -------------------------------
# STEP 6: Report Generation (FINAL FIX)
# -------------------------------
import os

print("\n📄 Generating Forensic Report...")

file_path = os.path.join(os.getcwd(), "forensic_report.txt")

with open(file_path, "w", encoding="utf-8") as f:
    f.write("SOCIAL MEDIA FORENSICS REPORT\n")
    f.write("="*40 + "\n\n")

    # Total posts
    f.write("Total Posts: " + str(len(data)) + "\n\n")

    # All posts
    f.write("All Posts:\n")
    for post in data:
        f.write(str(post) + "\n")

    # Malicious posts
    f.write("\nMalicious Posts:\n")
    for post in data:
        if detect_malicious(post["text"]):
            f.write(str(post) + "\n")

    # Suspicious users
    f.write("\nSuspicious Users:\n")
    for user, count in user_count.items():
        if count > 1 or "bot" in user.lower():
            f.write(user + "\n")

print("✅ Report saved at:", file_path)