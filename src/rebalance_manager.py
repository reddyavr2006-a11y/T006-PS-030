from allocation_engine import (
    get_target_allocation,
    should_rebalance
)


def generate_rebalances(
        subscribers,
        glide_paths):

    rebalances = []

    for subscriber in subscribers:

        allocation_mode = (
            subscriber[
                "allocation_mode"
            ]
        )

        if allocation_mode != "AUTO":
            continue

        fund = subscriber[
            "lifecycle_fund"
        ]

        age = 36

        target = (
            get_target_allocation(
                glide_paths,
                fund,
                age
            )
        )

        if target is None:
            continue

        sample_actual = {

            "E": target["E"] + 1,

            "C": target["C"],

            "G": target["G"] - 1
        }

        for scheme in [

            "E",

            "C",

            "G"
        ]:

            rebalance_needed, deviation = (
                should_rebalance(
                    target[scheme],
                    sample_actual[
                        scheme
                    ]
                )
            )

            action = (
                "REBALANCED"
                if rebalance_needed
                else "SKIPPED"
            )

            rebalances.append([

                subscriber[
                    "subscriber_id"
                ],

                "BIRTHDAY",

                age,

                fund,

                scheme,

                target[
                    scheme
                ],

                sample_actual[
                    scheme
                ],

                deviation,

                action
            ])

    return rebalances