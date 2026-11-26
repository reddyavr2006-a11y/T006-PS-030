from exit_engine import (
    calculate_superannuation_exit,
    calculate_premature_exit
)


def generate_exits(
        commands,
        transactions):

    exits = []

    corpus_lookup = {}

    for transaction in transactions:

        subscriber_id = transaction[0]

        invested_amount = float(
            transaction[6]
        )

        if subscriber_id not in corpus_lookup:

            corpus_lookup[
                subscriber_id
            ] = 0

        corpus_lookup[
            subscriber_id
        ] += invested_amount

    for command in commands:

        parts = command.split("|")

        if parts[0] != "EXIT":
            continue

        subscriber_id = parts[1]

        exit_date = parts[2]

        exit_type = parts[3]

        corpus = corpus_lookup.get(
            subscriber_id,
            0
        )

        if exit_type == "SUPERANNUATION":

            result = (
                calculate_superannuation_exit(
                    corpus
                )
            )

        elif exit_type == "PREMATURE":

            result = (
                calculate_premature_exit(
                    corpus
                )
            )

        else:

            continue

        exits.append([

            subscriber_id,

            exit_date,

            exit_type,

            result["status"],

            corpus,

            result["lump_sum"],

            result[
                "annuity_purchase"
            ],

            0
        ])

    return exits
