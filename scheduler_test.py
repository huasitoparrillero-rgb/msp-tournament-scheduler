from scheduler import Scheduler
from models.tournament import Tournament
from models.category import Category

torneo = Tournament()

torneo.add_category(
    Category(
        "12B",
        [
            [1,2,3],
            [4,5,6]
        ]
    )
)

scheduler = Scheduler(
    courts=6,
    friday_start="15:00",
    friday_end="20:00",
    saturday_start="10:00",
    saturday_end="20:00"
)

programacion = scheduler.generate(torneo)

for bloque in programacion:

    if bloque["match"] is not None:

        print(
            bloque["dia"],
            bloque["hora"],
            "CC"+str(bloque["cancha"]),
            bloque["match"]
        )