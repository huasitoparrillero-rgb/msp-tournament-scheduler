from datetime import datetime, timedelta


class Scheduler:

    def __init__(
        self,
        courts,
        friday_start,
        friday_end,
        saturday_start,
        saturday_end,
    ):

        self.courts = courts

        self.slots = []

        self.create_slots(
            "Viernes",
            friday_start,
            friday_end
        )

        self.create_slots(
            "Sábado",
            saturday_start,
            saturday_end
        )

    def create_slots(
        self,
        day,
        start,
        end
    ):

        hora = datetime.strptime(start, "%H:%M")
        fin = datetime.strptime(end, "%H:%M")

        while hora < fin:

            for cancha in range(1, self.courts + 1):

                self.slots.append(
                    {
                        "dia": day,
                        "hora": hora.strftime("%H:%M"),
                        "cancha": cancha,
                        "match": None
                    }
                )

            hora += timedelta(hours=1)

    def generate(self, tournament):

        partidos = []

        for categoria in tournament.get_categories():

            for partido in categoria.matches:

                partidos.append(partido)

        indice = 0

        for slot in self.slots:

            if indice >= len(partidos):
                break

            slot["match"] = partidos[indice]

            indice += 1

        return self.slots