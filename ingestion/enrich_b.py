def build_b_embedding_text(record):

    m = record["metadata"]

    return f"""
Act: {m.get('act_short','')}

Section:
{m.get('section_number','')}

Section Title:
{m.get('section_title','')}

Legal Topic:
{m.get('legal_topic','')}

Keywords:
{m.get('keywords','')}

Explanation:

{record['text']}
"""