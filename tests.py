import unittest
from functions.run_python import run_python_file
# from functions.get_files_info import get_files_info
# from functions.get_file_content import get_file_content
# from functions.write_file import write_file

class TestFunctions(unittest.TestCase):

    def test_1(self):
        res = run_python_file("calculator", "main.py")
        print(res)

    def test_2(self):
        res = run_python_file("calculator", "main.py", ["3 + 5"])
        print(res)

    def test_3(self):
        res = run_python_file("calculator", "tests.py")
        print(res)

    def test_4(self):
        res = run_python_file("calculator", "../main.py") 
        print(res)

    def test_5(self):
        res = run_python_file("calculator", "nonexistent.py")
        print(res)

#     def test_cur(self):
#         res = get_files_info("calculator", ".")
#         print(res)
#         self.assertEqual(
#             res, 
#             """Result for '.' directory:
# - tests.py: file_size=1342 bytes, is_dir=False
# - pkg: file_size=4096 bytes, is_dir=True
# - main.py: file_size=575 bytes, is_dir=False"""
#         )

#     def test_pkg(self):
#         res = get_files_info("calculator", "pkg")
#         print(res)
#         self.assertEqual(
#             res,
#             """Result for 'pkg' directory:
# - calculator.py: file_size=1737 bytes, is_dir=False
# - render.py: file_size=766 bytes, is_dir=False"""
#             )
        
#     def test_outside(self):
#         res = get_files_info("calculator", "/bin")
#         print(res)
#         self.assertEqual(
#             res,
#             """Result for '/bin' directory:
# Error: Cannot list "/bin" as it is outside the permitted working directory"""
#         )

#     def test_parent(self):
#         res = get_files_info("calculator", "../")
#         print(res)
#         self.assertEqual(
#             res,
#             """Result for '../' directory:
# Error: Cannot list "../" as it is outside the permitted working directory"""
#         )

#     def test_main(self):
#         res = get_file_content("calculator", "main.py")
#         print(res)      
    
#     def test_calc(self):
#         res = get_file_content("calculator", "pkg/calculator.py")
#         print(res)
    
#     def test_bin(self):
#         res = get_file_content("calculator", "/bin/cat")
#         print(res)
    
#     def test_unk(self):
#         res = get_file_content("calculator", "pkg/does_not_exist.py")
#         print(res)

    # def test_wlorem(self):
    #     res = write_file("calculator", "lorem.txt", "wait, this isn't lorem ipsum")
    #     print(res)
    
    # def test_w_morelorem(self):
    #     res = write_file("calculator", "pkg/morelorem.txt", "lorem ipsum dolor sit amet")
    #     print(res)
    
    # def test_w_tmp(self):
    #     res = write_file("calculator", "/tmp/temp.txt", "this should not be allowed")
    #     print(res)


if __name__ == '__main__':
    unittest.main()


    
        
    