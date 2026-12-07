import requests

URL = "https://api-colombia.com/api/v1/TypicalDish"


def dish_fetch(dish_id):
    response = requests.get(f"{URL}/{dish_id}", timeout=10)
    response.raise_for_status()
    return response.json()


def get_dishes():
    response = requests.get(URL, timeout=10)
    response.raise_for_status()
    return response.json()


def show_dish(dish):
    print("\n------------------------------")
    print("Plato:", dish.get("name", "Sin nombre"))
    print("ID:", dish.get("id", "N/A"))
    dept = dish.get("department")
    if isinstance(dept, dict):
        print("Departamento:", dept.get("name", "No especificado"))
    print("Descripcion:", dish.get("description", "Sin descripcion"))
    print("------------------------------")


def main():
    print("Parcer@, cargando los platos tipicos de Colombia...")
    try:
        dishes = get_dishes()
    except Exception as e:
        print("Uy, no se pudieron cargar los platos:", e)
        return

    while True:
        print("\n=== Menu de Platos Tipicos de Colombia ===")
        print("1. Ver todos los platos")
        print("2. Buscar por nombre")
        print("3. Ver detalle por ID")
        print("0. Salir")

        opcion = input("Escoge una opcion: ").strip()

        if opcion == "1":
            for i, dish in enumerate(dishes, start=1):
                print(f"{i}. {dish.get('name')} (ID: {dish.get('id')})")

        elif opcion == "2":
            busqueda = input("Escribe el nombre del plato a buscar: ").strip().lower()
            encontrados = [
                d for d in dishes if busqueda in str(d.get("name", "")).lower()
            ]
            if not encontrados:
                print("No encontre ningun plato con ese nombre.")
            else:
                for dish in encontrados:
                    print(f"- {dish.get('name')} (ID: {dish.get('id')})")

        elif opcion == "3":
            dish_id = input("Digita el ID del plato: ").strip()
            if not dish_id.isdigit():
                print("Pilas pues, tienes que escribir un numero.")
                continue
            try:
                dish = dish_fetch(int(dish_id))
                show_dish(dish)
            except Exception:
                print("No existe un plato con ese ID.")

        elif opcion == "0":
            print("Nos vemos pues")
            break

        else:
            print("Esa opcion no vale, intenta de nuevo.")


if __name__ == "__main__":
    main()