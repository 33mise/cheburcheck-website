# class Iter:
#     def __init__(self, stations):
#         self.stations = stations
#         self.i = 0

#     def next(self):
#         if self.i < len(self.stations) - 1:
#             self.i += 1
#         return self.stations[self.i]

#     def prev(self):
#         if self.i > 0:
#             self.i -= 1
#         return self.stations[self.i]


# radio = Iter(["ыыыы 103.0", "ааааа 100.5", " о 88.0"])

# print(radio.next())
# print(radio.next())
# print(radio.next())
# print(radio.prev())
# print(radio.prev())

class jobsite:
    def __init__(self):
        self.subscribers = []

    def subscribes(self, user):
        self.subscribers.append(user)

    def publish(self, vacancy):
        print("новая вакансия", vacancy)
        for user in self.subscribers:
            user.notify(vacancy)

class user:
    def __init__(self, name):
        self.name = name

    def notify (self, vacancy):
        print (f" {self.name} получил уведом {vacancy}")

site = jobsite()

site.subscribes(user("Михаил"))
site.subscribes(user("Стас"))
site.subscribes(user("Ваня"))

site.publish("работник крутой работы")


