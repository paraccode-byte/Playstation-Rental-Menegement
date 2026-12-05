from . import func
from datetime import datetime, timedelta
import os
import sys


def clear():
    os.system("cls" if os.name == "nt" else "clear")

def handler_CRUD():
    try:
        clear()
        input_user = int(input(func.crud_list()))
        
        if input_user == 1:
            clear()
            print(func.header('MENAMBAHKAN'))
            
            table_number = input("INPUT NOMOR MEJA: ")
            name = input("INPUT NAMA: ")
            duration = int(input("INPUT DURASI (JAM): "))
            finish = datetime.now() + timedelta(hours=duration)
            
            edit = func.create(
                table_number,
                name,
                duration,
                int(datetime.now().timestamp()),
                int(finish.timestamp()),
            )
            
            if edit: print(func.footer("TAMBAHKAN"))
            else: print("INVALID INPUT!")

        elif input_user == 2:
            clear()
            print(func.header('MENGUPDATE'))
            
            table_number = input("INPUT NOMOR MEJA: ")
            properti = int(input(func.update_prop_list()))

            if properti == 1:
                name = input("INPUT NAMA: ")
                edit = func.update(table_number, {"name": name})
            elif properti == 2:
                duration = int(input("INPUT DURASI (JAM): "))
                edit = func.update(table_number, {"duration": duration})
            else:
                return print("Please enter the correct number")

            if edit: print(func.footer("PERBAHARUI"))
            else:
                print("--------- ------- ----------")
                print("---- ID TIDAK DI TEMUKAN ---")
                print("--------- ------- ----------")

                
        elif input_user == 3:
            clear()
            print(func.header(" MENGHAPUS "))
            table_number = input("INPUT NOMOR MEJA: ")
            edit = func.delete(table_number)
            if edit: print(func.footer("  HAPUS  "))
            else:
                print("--------- ------- ----------")
                print("---- ID TIDAK DI TEMUKAN ---")
                print("--------- ------- ----------")


        else:
            print("Invalid Input!")
            handler_CRUD()

    except Exception as err:
        print(err)
