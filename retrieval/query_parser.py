import re


def detect_section(query):

    query = query.lower()

    patterns = [

        r"section\s+([0-9]+[a-z]?)",

        r"s\.\s*([0-9]+[a-z]?)",

        r"u/s\s*([0-9]+[a-z]?)",

        r"\b([0-9]+[a-z]?)\s*ipc\b",

        r"\b([0-9]+[a-z]?)\s*bns\b"
    ]

    for pattern in patterns:

        match = re.search(
            pattern,
            query
        )

        if match:

            return (
                match.group(1)
                .upper()
            )

    return None


def detect_act(query):

    query = query.lower()

    if "ipc" in query:
        return "ipc"

    if "indian penal code" in query:
        return "ipc"

    if "bns" in query:
        return "bns"

    if "bharatiya nyaya sanhita" in query:
        return "bns"

    if "crpc" in query:
        return "crpc"

    if "cpc" in query:
        return "cpc"

    return None


def parse_query(query):

    return {

        "section":
        detect_section(query),

        "act":
        detect_act(query)
    }


if __name__ == "__main__":

    tests = [

        "What is Section 302 IPC",

        "Explain 420 IPC",

        "u/s 304B",

        "s. 120B IPC",

        "What is murder"
    ]

    for t in tests:

        print(
            t,
            "->",
            parse_query(t)
        )