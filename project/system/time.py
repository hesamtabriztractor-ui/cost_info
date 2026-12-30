import datetime
class Time:
     @staticmethod
     def today():
         today=datetime.datetime.now()
         return today.strftime("%Y-%m-%d")
