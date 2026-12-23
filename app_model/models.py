
"""
models.py - Additional classes for the COVID-19 project.

CountryRecord represents one country.
CovidDataset manages multiple country records.
"""


# Class 1: Represents one country

class CountryRecord:

    def __init__(self, country, continent, cases):
        self.country = country
        self.continent = continent
        self.cases = int(cases)

    def display_details(self):
        return f"{self.country} ({self.continent}): {self.cases} cases"


# Class 2: Represents the complete COVID-19 dataset

class CovidDataset:

    def __init__(self, dataframe):
        self.records = []

        for index, row in dataframe.iterrows():

            country = CountryRecord(
                row["Country"],
                row["Continent"],
                row["Cases"]
            )

            self.records.append(country)

    def get_country_count(self):
        return len(self.records)

    def get_total_cases(self):
        total = 0

        for country in self.records:
            total = total + country.cases

        return total

    def get_average_cases(self):

        if len(self.records) == 0:
            return 0

        average = self.get_total_cases() / len(self.records)

        return round(average, 2)

    def get_highest_case_country(self):

        if len(self.records) == 0:
            return None

        highest = self.records[0]

        for country in self.records:

            if country.cases > highest.cases:
                highest = country

        return highest
