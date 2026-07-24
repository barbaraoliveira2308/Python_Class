hour = int(input("Hora de início (horas): "))
mins = int(input("Hora de início (minutos): "))
dura = int(input("Duração do evento (minutos): "))


mins = mins + dura
hour = hour + mins//60
mins = mins % 60
hour = hour % 24
termina= f"{hour:02}:{mins:02}"

print("Evento terminará às", termina)
