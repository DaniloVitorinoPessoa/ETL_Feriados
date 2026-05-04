from extract import extract_datas
from transform import transform_datas
from load import cria_xlsx

def main():
    conect =  extract_datas()
    transform = transform_datas(conect)
    cria = cria_xlsx(transform)
    return None

if __name__ == "__main__":
    main()