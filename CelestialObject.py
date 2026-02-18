class CelestialObject:

    def __init__(self, name, type, visibleMonths, hemisphere, viewingTime):
        self.name = name
        self.type = type
        self.visibleMonths = visibleMonths
        self.hemisphere = hemisphere
        self.viewingTime = viewingTime


    def isVisible(self, month, hemisphere):         # returns True if object is visible based on month and location.
        return (month in self.visibleMonths) and (self.hemisphere == "both" or
                                                  self.hemisphere == hemisphere)


    def printInfo(self):    # Formatted string with the objects information.
        print(f'{self.name}:\n{self.type}\nBest time to view: {self.viewingTime}\n')