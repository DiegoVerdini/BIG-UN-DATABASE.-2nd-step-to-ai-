import pandas as pd

df = pd.read_csv(
    r"Packages\data\Life-Expectancy-Data-Updated.csv",
    dtype={
        "Country": pd.StringDtype(),
        "Region": pd.StringDtype()
    }
)

print(df.info())
print(df.columns)

def Countryselect():
    country = input("Country? ").title()
    country_df = df[df["Country"] == country]
    return country_df

def regionselect():
  
    print("Tutte le regioni:", df["Region"].unique())
    region = input("Region: ").title()
    
    region_data = df[df["Region"] == region]
    if region_data.empty:
        print("Notvalid")
        return
    

    region_df = region_data[region_data["Year"] == region_data["Year"].max()]
    

    region_dflf = region_df["Life_expectancy"].mean()
    region_dfid = region_df["Infant_deaths"].mean()
    region_dfsy = region_df["Schooling"].mean()
    
    what = input("What to print? average life expectancy(0), infant deaths(1), schooling(2), all(3),: ")
    if what == "0":
        print("Life expectancy averge:", region_dflf)
        print("max: ", region_df["Life_expectancy"].max(),region_df[region_df["Life_expectancy"] == region_df["Life_expectancy"].max()]["Country"].values)
        print("min: ", region_df["Life_expectancy"].min(),region_df[region_df["Life_expectancy"] == region_df["Life_expectancy"].min()]["Country"].values)
        print("median:", region_df["Life_expectancy"].median())
    elif what == "1":
        print("Infant deaths averge:", region_dfid)
        print("max: ", region_df["Infant_deaths"].max(),region_df[region_df["Infant_deaths"] == region_df["Infant_deaths"].max()]["Country"].values)
        print("min: ", region_df["Infant_deaths"].min(),region_df[region_df["Infant_deaths"] == region_df["Infant_deaths"].min()]["Country"].values)
        print("median:", region_df["Infant_deaths"].median())
    elif what == "2":
        print("Schooling averge:", region_dfsy)
        print("max: ", region_df["Schooling"].max(),region_df[region_df["Schooling"] == region_df["Schooling"].max()]["Country"].values)
        print("min: ", region_df["Schooling"].min(),region_df[region_df["Schooling"] == region_df["Schooling"].min()]["Country"].values)
        print("median:", region_df["Schooling"].median())
    else:
        print("Life expectancy average:", region_dflf)
        print("Infant deaths average:", region_dfid)
        print("Schooling average:", region_dfsy)
        

def Yearselect(country_df):
    year = int(input("Select valid year. To return to country write 0: "))
    if year == 0:
        return None  
    else:
        year_df = country_df[country_df["Year"] == year]
        return year_df

def cspecific():
    while True:
        country_df = Countryselect()
        if country_df.empty:
            print("not valid")
            continue
        print(country_df)
        
        year_df = Yearselect(country_df)
        if year_df is not None:
            print(year_df)
        else:
            break


function = input("Function: cspecific(0), rspecific(1): ")
if function == "0":
    cspecific()
elif function == "1":
    regionselect()
else:
    print("not valid")


