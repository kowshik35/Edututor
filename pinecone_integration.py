# Milestone 5: Pinecone Integration (simulated if no key)
import os
def upsert_vector_simulated(index_name, uid, vector):
    # In production, use pinecone.init and index.upsert
    print(f"Simulated upsert to {index_name}: id={uid}, dim={len(vector)}")
if __name__ == '__main__':
    upsert_vector_simulated('edututor-ai', 'student_1', [0.1,0.2,0.3,0.4])
