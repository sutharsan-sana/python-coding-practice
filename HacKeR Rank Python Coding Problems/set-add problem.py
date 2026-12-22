N = int(input())
countries = [country for country in input().split()]
distinct_countries = set(countries)
print(len(distinct_countries))