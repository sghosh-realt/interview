import statsmodels.datasets as smds
import pandas as pd

def main():
    df = smds.get_rdataset('AirPassengers').data
    df.to_csv('air_passengers.csv', index=False)

if __name__ == "__main__":
    main()
