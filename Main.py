from agents.classifier import classify_document
from agents.hitl import human_review
from agents.database import store_cease_document
from agents.archive import archive_document
from agents.audit import log_action

def process_document(doc_name, text):
    classification = classify_document(text)

    if classification == "cease":
        store_cease_document(doc_name, text)
        log_action(doc_name, classification, "stored in database")

    elif classification == "uncertain":
        final_decision = human_review(text)

        if final_decision == "cease":
            store_cease_document(doc_name, text)
            log_action(doc_name, "uncertain→cease", "stored in database")
        else:
            archive_document(doc_name)
            log_action(doc_name, "uncertain→irrelevant", "archived")

    else:
        archive_document(doc_name)
        log_action(doc_name, classification, "archived")


if __name__ == "__main__":
    sample_text = input("Enter document text:\n")
    process_document("doc1.txt", sample_text)
