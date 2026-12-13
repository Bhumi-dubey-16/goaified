from search import search

in_policies = [
    "How many sick leaves do I get?",
    "How do I reset my password?",
    "How much can I spend on a hotel?",
    "What should I do if my laptop is stolen?",
    "I have a fever, can I stay home?",
]

not_in_policies = [
    "What is the pet insurance policy?",
    "Who won the last cricket World Cup?",
    "Is there a gym in the office?",
    "When will I get a promotion?",
    "What is the maternity leave policy?",
]

print("IN POLICIES")
for question in in_policies:
    best = search(question)[0]
    print(round(best[4], 2), "|", question, "->", best[2])

print("NOT IN POLICIES")
for question in not_in_policies:
    best = search(question)[0]
    print(round(best[4], 2), "|", question, "->", best[2])