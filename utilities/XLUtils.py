import openpyxl
class excel_methods:

    @staticmethod
    def read_data_from_excel(file_path,sheet_name,row_num,column_num):
        excel_file = openpyxl.load_workbook(file_path)
        sheet = excel_file[sheet_name]
        return sheet.cell(row= row_num , column= column_num).value

    @staticmethod
    def write_data_in_excel(file_path,sheet_name,row_num,column_num,data):
        excel_file = openpyxl.load_workbook(file_path)
        sheet = excel_file[sheet_name]
        sheet.cell(row_num,column_num).value = data
        excel_file.save(file_path)
        excel_file.close()

    @staticmethod
    def get_count_rows(file_path,sheet_name):
        excel_file = openpyxl.load_workbook(file_path)
        sheet = excel_file[sheet_name]
        return sheet.max_row






