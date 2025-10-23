import csv, json 


def convert_csv(file_name,new_file_name):
    datos=[]
    
    try:
        with open(file_name,'r') as archivo:
            
           lector_csv=csv.DictReader(archivo)
           
           for dato in lector_csv:
               datos.append(dato)
              
        with open(new_file_name,'w') as json_file:
            json.dump(datos, json_file, indent=4)
            print('Json creado') 

    except:
        print("Hubo un error al leer el archivo")
        
    return datos





print(convert_csv('employees.csv','employees.json'))