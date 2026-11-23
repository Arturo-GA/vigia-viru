"""Agrega precipitación diaria de seis cuencas y anomalías oceánicas mensuales."""
from pathlib import Path
from zipfile import ZipFile
import argparse
import pandas as pd

STATIONS = dict(tumbes="PE_4724A3F6", chira="PE_47E9177A", chancay="PE_200907",
                jequetepeque="PE_201204", chicama="PE_211001", santa="PE_211408")


def aggregate(archive, sst):
    weather = pd.read_csv(sst, sep=r"\s+").iloc[:, [0, 1, 3, 9]].copy()
    weather.columns = ["year", "month", "nino12", "nino34"]
    weather.index = pd.PeriodIndex.from_fields(year=weather.year, month=weather.month, freq="M")
    weather = weather[["nino12", "nino34"]]
    with ZipFile(archive) as bundle:
        for basin, station in STATIONS.items():
            with bundle.open(f"CAMELS-PE/03_timeseries/by_catchment/{station}.csv") as stream:
                rain = pd.read_csv(stream, usecols=["date", "prec"], parse_dates=["date"]).set_index("date").prec
            rain = rain.where(rain >= 0).asfreq("D")
            groups = rain.groupby(rain.index.to_period("M"))
            monthly = groups.mean().where(groups.count() >= .85 * groups.size().index.days_in_month)
            normal = monthly.loc["1982":"2009"].groupby(lambda p: p.month)
            avg, sd = normal.mean(), normal.std()
            weather[basin] = [(monthly.get(p, float("nan"))-avg[p.month])/max(sd[p.month], .01)
                              for p in weather.index]
    weather.loc["2010-01":"2025-12"].to_csv(Path(__file__).with_name("clima.csv"), index_label="fecha")


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("zip_camels")
    parser.add_argument("indices_noaa")
    args = parser.parse_args()
    aggregate(args.zip_camels, args.indices_noaa)
