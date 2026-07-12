import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
import os

# Ensure outputs directory exists for saving plots
os.makedirs("plots", exist_ok=True)

# Load dataset
# In Colab: path = "/content/drive/MyDrive/covid 19/patient.csv"
path = "patient.csv"
if not os.path.exists(path):
    print(f"Error: '{path}' not found in the current directory. Please place the CSV file here to run the analysis.")
    # Exit or create a dummy dataset for verification
    exit(1)

df = pd.read_csv(path)

# --- dataset exploration ---
print("--- Dataset Rows and Columns ---")
print(df.shape)

print("\n--- Column Names ---")
print(df.columns)

print("\n--- Dataset Info ---")
df.info()

print("\n--- Missing Value Counts ---")
print(df.isnull().sum())

# --- data preprocessing ---
if "birth_year" in df.columns:
    df["age"] = 2020 - df["birth_year"]
    print("\n--- Preprocessed Age Columns (First 5 Rows) ---")
    print(df[["birth_year", "age"]].head())

# --- data visualization ---
print("\nGenerating and saving plots...")

# 1. Gender Distribution Countplot
plt.figure(figsize=(6, 4))
sns.countplot(x="sex", data=df)
plt.title("Gender Distribution")
plt.savefig("plots/gender_distribution.png", dpi=150)
plt.show()
plt.close()

# 2. Age Distribution Histplot
if "age" in df.columns:
    plt.figure(figsize=(8, 5))
    sns.histplot(df["age"].dropna(), bins=20)
    plt.title("Age Distribution")
    plt.savefig("plots/age_distribution.png", dpi=150)
    plt.show()
    plt.close()

# 3. Country Distribution Bar Plot
if "country" in df.columns:
    plt.figure(figsize=(8, 5))
    df["country"].value_counts().plot(kind="bar", figsize=(8, 5))
    plt.title("Country Distribution")
    plt.xticks(rotation=45)
    plt.tight_layout()
    plt.savefig("plots/country_distribution.png", dpi=150)
    plt.show()
    plt.close()

# 4. Top 10 Affected Regions Bar Plot
if "region" in df.columns:
    plt.figure(figsize=(10, 5))
    df["region"].value_counts().head(10).plot(kind="bar", figsize=(10, 5))
    plt.title("Top 10 Affected Regions")
    plt.xticks(rotation=45)
    plt.tight_layout()
    plt.savefig("plots/top_10_regions.png", dpi=150)
    plt.show()
    plt.close()

# 5. Infection Sources Bar Plot
if "infection_reason" in df.columns:
    plt.figure(figsize=(10, 5))
    df["infection_reason"].value_counts().head(10).plot(kind="bar", figsize=(10, 5))
    plt.title("Infection Sources")
    plt.xticks(rotation=45)
    plt.tight_layout()
    plt.savefig("plots/infection_sources.png", dpi=150)
    plt.show()
    plt.close()

# 6. Patient Outcomes Countplot
if "state" in df.columns:
    plt.figure(figsize=(6, 4))
    sns.countplot(x="state", data=df)
    plt.title("Patient Outcomes")
    plt.savefig("plots/patient_outcomes.png", dpi=150)
    plt.show()
    plt.close()

# 7. Contact Exposure Boxplot
if "contact_number" in df.columns:
    plt.figure(figsize=(8, 4))
    sns.boxplot(x=df["contact_number"])
    plt.title("Contact Exposure")
    plt.savefig("plots/contact_exposure.png", dpi=150)
    plt.show()
    plt.close()

# --- datetime conversions and recovery calculation ---
if "confirmed_date" in df.columns and "released_date" in df.columns:
    df["confirmed_date"] = pd.to_datetime(df["confirmed_date"])
    df["released_date"] = pd.to_datetime(df["released_date"])
    if "deceased_date" in df.columns:
        df["deceased_date"] = pd.to_datetime(df["deceased_date"])
        
    df["recovery_days"] = (df["released_date"] - df["confirmed_date"]).dt.days
    print("\n--- Recovery Analysis ---")
    print("Average Recovery Days:", round(df["recovery_days"].mean(), 2))
    
    # 8. Recovery Time Distribution Histplot
    plt.figure(figsize=(8, 5))
    sns.histplot(df["recovery_days"].dropna(), bins=20)
    plt.title("Recovery Time Distribution")
    plt.savefig("plots/recovery_time_distribution.png", dpi=150)
    plt.show()
    plt.close()

# 9. Correlation Matrix Heatmap
corr_cols = [col for col in ["age", "infection_order", "contact_number", "recovery_days"] if col in df.columns]
if len(corr_cols) > 1:
    corr_data = df[corr_cols]
    corr = corr_data.corr()
    plt.figure(figsize=(8, 6))
    sns.heatmap(corr, annot=True)
    plt.title("Correlation Matrix")
    plt.tight_layout()
    plt.savefig("plots/correlation_matrix.png", dpi=150)
    plt.show()
    plt.close()

print("\nAnalysis complete! Visualizations have been saved in the 'plots/' directory.")
