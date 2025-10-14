"""
Escriba el codigo que ejecute la accion solicitada.
"""

# pylint: disable=import-outside-toplevel
<<<<<<< HEAD
import zipfile, os
import pandas as pd
from datetime import datetime
=======
>>>>>>> 74d71f67b209d822d1bc37f3077807549d96e6b2


def clean_campaign_data():
    """
    En esta tarea se le pide que limpie los datos de una campaña de
    marketing realizada por un banco, la cual tiene como fin la
    recolección de datos de clientes para ofrecerls un préstamo.

    La información recolectada se encuentra en la carpeta
    files/input/ en varios archivos csv.zip comprimidos para ahorrar
    espacio en disco.

    Usted debe procesar directamente los archivos comprimidos (sin
    descomprimirlos). Se desea partir la data en tres archivos csv
    (sin comprimir): client.csv, campaign.csv y economics.csv.
    Cada archivo debe tener las columnas indicadas.

    Los tres archivos generados se almacenarán en la carpeta files/output/.

    client.csv:
    - client_id
    - age
    - job: se debe cambiar el "." por "" y el "-" por "_"
    - marital
    - education: se debe cambiar "." por "_" y "unknown" por pd.NA
    - credit_default: convertir a "yes" a 1 y cualquier otro valor a 0
    - mortage: convertir a "yes" a 1 y cualquier otro valor a 0

    campaign.csv:
    - client_id
    - number_contacts
    - contact_duration
    - previous_campaing_contacts
    - previous_outcome: cmabiar "success" por 1, y cualquier otro valor a 0
    - campaign_outcome: cambiar "yes" por 1 y cualquier otro valor a 0
    - last_contact_day: crear un valor con el formato "YYYY-MM-DD",
        combinando los campos "day" y "month" con el año 2022.

    economics.csv:
    - client_id
    - const_price_idx
    - eurobor_three_months



    """
    input_path = "files/input/"
    output_path = 'files/output/'
    dfs = list()
    # Exploro el folder con la lista de archivos comprimidos
    for zipped_file in os.listdir(input_path):
        # Solo leo los que estén comprimidos
        if zipped_file.endswith(".zip"):
            file_path = os.path.join(input_path,zipped_file)
            # leo la lista de archivos .csv sin descomprimir
            with zipfile.ZipFile(file_path, 'r') as file:
                for unzipped_file in file.namelist():
                    with file.open(unzipped_file, 'r') as data:
                        # por cada iteración creo un df y luego una lista
                        # de dfs (esto me ayuda a no repetir los headers)
                        df = pd.read_csv(data, index_col=0)
                        dfs.append(df)

    final_df = pd.concat(dfs, ignore_index=True)
    # Limpieza de columnas de acuerdo con el lab
    final_df['job'] = final_df.job.str.replace(".","").str.replace("-","_")
    final_df['education'] = final_df['education'].str.replace(".","_")
    final_df['education'] = final_df['education'].apply(lambda x: pd.NA if x == 'unknown' else x)
    final_df['credit_default'] = final_df.credit_default.apply(lambda x: 1 if x == "yes" else 0)
    final_df['mortgage'] = final_df.mortgage.apply(lambda x: 1 if x == "yes" else 0)
    final_df['previous_outcome'] = final_df.previous_outcome.apply(lambda x: 1 if x =="success" else 0)
    final_df['campaign_outcome'] = final_df.campaign_outcome.apply(lambda x: 1 if x =="yes" else 0)
    final_df['year'] = '2022'
    final_df['month'] = final_df.month.apply(lambda x: f'{datetime.strptime(x, '%b').month:02d}')
    final_df['last_contact_date'] = pd.to_datetime(final_df[['year','month','day']])

    # Creando dfs limpios para exportar la data
    client_df = final_df[['client_id','age','job','marital','education',
                        'credit_default', 'mortgage']]

    campaign_df = final_df[['client_id', 'number_contacts', 'contact_duration',
                            'previous_campaign_contacts','previous_outcome',
                            'campaign_outcome', 'last_contact_date']]

    economics_df = final_df[['client_id', 'cons_price_idx','euribor_three_months']]

    print(final_df.columns)

    client_df.value_counts()
    # Si no existe, crea la carpeta output, si existe no hace nada
    os.makedirs(output_path, exist_ok=True)

    client_df.to_csv(f'{output_path}/client.csv',index=False)
    campaign_df.to_csv(f'{output_path}/campaign.csv',index=False)
    economics_df.to_csv(f'{output_path}/economics.csv',index=False)

    return campaign_df, economics_df, client_df


if __name__ == "__main__":
    #clean_campaign_data()
    a,b,c= clean_campaign_data()

    print(a.value_counts())

