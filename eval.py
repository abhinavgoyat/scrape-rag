from data_handler import DataHandler

tests=[
    ("Which quote talks about miracles?", "miracle"),
    ("What was said about our choices and abilities?", "our choices"),
    ("Who spoke about people who don't enjoy reading novels?", "good novel"),
    ("Is being imperfect a good thing?", "Imperfection is beauty"),
    ("What is a day with no sun like?", "without sunshine"),
    ("How is a woman's strength compared to tea?", "tea bag"),
    ("Whose advice says character matters more than achievement?", "man of value"),
    ("Should I pretend to be someone else so people like me?", "hated for what you are"),
    ("What was said about not giving up after many mistakes?", "10,000 ways"),
    ("How can I tell whether I really know a topic?", "six year old"),
    ("Why do some marriages turn out badly?", "unhappy marriages"),
    ("Which quote is about things not going as we intended?", "other plans"),
    ("What does getting mad cost you?", "sixty seconds"),
    ("Does attending a place of worship make someone religious?", "make you a Christian"),
    ("How can parents raise smarter kids?", "read them fairy tales"),
    ("How did someone picture heaven?", "kind of library"),
    ("Can an older person still change who they are?", "never too late"),
    ("Which quote compares staying steady to cycling?", "riding a bicycle"),
    ("Does having no fixed direction mean you've gone astray?", "wander are lost"),
    ("Why should we try to see things from another's side?", "climb inside of his skin"),
]

handler = DataHandler()
hits=0

for question,expected in tests:
    docs,_= handler.retrieve(question)
    found = any(expected.lower() in doc.lower() for doc in docs)
    hits += found
    print("PASS" if found else "FAIL", question)

print(f"\n Hit rate: {hits}/{len(tests)}")