import mysql.connector
from datetime import datetime
import re

def connect():
    conn = mysql.connector.connect(
        host="localhost",
        user="root",
        password="new_password",
        database="scheduledb"
    )
    conn.autocommit = False
    return conn
    
def get_all_tables(cursor):
    cursor.execute("SHOW TABLES;")
    return [table[0] for table in cursor.fetchall()]

def get_table_columns(cursor, table_name):
    cursor.execute(f"DESCRIBE {table_name};")
    return cursor.fetchall()  # Each: (Field, Type, Null, Key, Default, Extra)

def create_record(cursor, table_name, columns):
    foreign_key_map = {
    'genrefk': ('genre', 'genre_id'),
    'showtypefk': ('showtype', 'showtype_id'),
    'userfk': ('users', 'user_id'),
    'showfk': ('shows', 'show_id'),
    }

    values = []
    for col in columns:
        field, dtype, is_nullable, key, default, extra = col
        if "auto_increment" in extra.lower():
            print(f"Skipping auto-increment column: {field}")
            continue
        user_input = input(f"Enter value for {field} ({dtype}): ")
        if user_input == "" and is_nullable == "YES":
            values.append("NULL")
        elif dtype.startswith("varchar") or "char" in dtype or "text" in dtype:
            values.append(f"'{user_input}'")
        elif "date" in dtype:
            date_value = datetime.strptime(user_input, "%Y-%m-%d")
            values.append(f"'{date_value.strftime('%Y-%m-%d')}'")
        else:
            values.append(user_input)
    try:
        insert_cols = [col[0] for col in columns if "auto_increment" not in col[5].lower()]
        query = f"INSERT INTO {table_name} ({', '.join(insert_cols)}) VALUES ({', '.join(values)});"
        cursor.execute(query)
        print("✅ Record inserted successfully.")
    except Exception as e:
        error_message = str(e).lower()
    
        if "foreign key" in error_message or "violates foreign key constraint" in error_message:
            print("❌ Foreign key constraint failed.")
        
        # Try to find the FK column based on known mappings
            for fk_column, (ref_table, ref_column) in foreign_key_map.items():
                if fk_column in error_message:
                    print(f"🔍 Foreign key failed on column `{fk_column}`.")
                    print(f"📋 Fetching valid values from `{ref_table}.{ref_column}`...")

                    try:
                        cursor.execute(f"SELECT DISTINCT {ref_column} FROM {ref_table};")
                        valid_values = cursor.fetchall()
                        print(f"✅ Valid values for `{fk_column}`: {[row[0] for row in valid_values]}")
                    except Exception as fetch_error:
                        print(f"⚠️ Could not fetch values from `{ref_table}`: {fetch_error}")
                    break
        else:
            print("⚠️ Could not identify which foreign key failed. Check your foreign_key_map.")

    
        print(f"Error details: {e}")

    ##insert_cols = [col[0] for col in columns if "auto_increment" not in col[5].lower()]
    #query = f"INSERT INTO {table_name} ({', '.join(insert_cols)}) VALUES ({', '.join(values)});"
    #cursor.execute(query)
    #print("✅ Record inserted successfully.")

def retrieve_records(cursor, table_list):
	
    tname = ",".join(f"{table}" for table in table_list)
    selectcondition=input("Enter SELECT conditon: ")
    join_condition = input("Enter JOIN clause or press enter to skip: ")
    group_by_condition = input("Enter GROUP BY condition (or press enter to skip): ")
    having_condition = input("Enter HAVING condition , or press enter to skip: ")
    where_condition = input("Enter WHERE condition (or press enter to fetch all): ")
    ordercondition=input("Enter ORDERBY condition to see in a particular order (or press enter to see in any order )")
    query = f"SELECT {selectcondition} FROM {tname}"
    if join_condition.strip():
        query += f" {join_condition}"
    if where_condition.strip():
        query += f" WHERE {where_condition}"
    if group_by_condition.strip():
        query += f" GROUP BY {group_by_condition}"
    if having_condition.strip():
        query += f" HAVING {having_condition}"
    if ordercondition.strip():
        query +=f" ORDER BY {ordercondition}"

    
    query += ";"


    cursor.execute(query)
    rows = cursor.fetchall()

    if not rows:
        print("No records found.")
    else:
        for row in rows:
            print(row)

def update_record(cursor, table_name):
    set_clause = input("Enter SET clause (e.g., name='John', age=30): ")
    condition = input("Enter WHERE clause (e.g., id=2): ")

    query = f"UPDATE {table_name} SET {set_clause} WHERE {condition};"
    cursor.execute(query)
    print("✅ Record(s) updated successfully.")

def delete_record(cursor, table_name):
    condition = input("Enter WHERE clause for deletion (e.g., id=2): ")

    query = f"DELETE FROM {table_name} WHERE {condition};"
    cursor.execute(query)
    print("🗑️ Record(s) deleted successfully.")
def main():
    conn = connect()
    cursor = conn.cursor()

    try:
        while True:
        
            operation = input("\nEnter operation (Add / Retrieve / Update / Delete / Exit): ").strip().lower()
            if operation == 'exit':
                print("👋 Exiting...")
                break

            tables = get_all_tables(cursor)
            print("\n📋 Available Tables:")
            
            for t in tables:
                print("-", t)
            table_list=[]
            nooftables=(int)(input("Enter no of tables: ").strip())
            for i in range(nooftables):
                table_name = input("\nEnter table name: ").strip()
                if table_name not in tables:
                    print("❌ Invalid table name.")
                    continue
                table_list.append(table_name)
            columns = get_table_columns(cursor, table_list[0])
            found=False
            if operation == 'add':
                create_record(cursor, table_list[0], columns)
            elif operation == 'retrieve':
                rt=input("retrieve - shows / user-shows // popular-shows // release-schedule  (or press enter for any other :")
                if rt=='shows':
                    found=True
                    query="SELECT show_name FROM shows;"
                elif rt=='user-shows' : 
                    found=True
                    query="SELECT users.user_name, shows.show_name FROM users JOIN user_show 	ON users.user_id = user_show.userfk JOIN shows ON shows.show_id = user_show.showfk;"
                elif rt=='popular-shows':
                    found=True
                    query="SELECT s.show_name, COUNT(us.userfk) AS watch_count FROM shows s LEFT JOIN user_show us ON s.show_id = us.showfk GROUP BY s.show_id, s.show_name ORDER BY watch_count DESC;"
                elif rt=='release-schedule' :
                    found=True
                    query="SELECT s.show_name, g.genre_name, st.showtype_name, rs.release_day, rs.release_time, rs.release_freq FROM shows s JOIN genre g ON s.genrefk = g.genre_id JOIN showtype st ON   s.showtypefk = st.showtype_id LEFT JOIN release_schedule rs ON s.show_id = rs.showfk;"
                if found:
                
                    cursor.execute(query)
                    rows = cursor.fetchall()

                    if not rows:
                        print("No records found.")
                    else:
                        for row in rows:
                            print(row)
                else :
                    retrieve_records(cursor, table_list)
                
            elif operation == 'update':
                update_record(cursor, table_list[0])
            elif operation == 'delete':
                delete_record(cursor, table_list[0])
            else:
                print("❌ Invalid operation. Please choose Create, Retrieve, Update, Delete, or Exit.")
            commit_choice = input("Do you want to commit the changes? (yes/no)")
            if commit_choice == 'yes':
                conn.commit()
            else:
                conn.rollback()
    except mysql.connector.Error as err:
        print("❗ Error:", err)
    finally:
        cursor.close()
        conn.close()

if __name__ == "__main__":
    main()

