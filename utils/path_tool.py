import os
# 提供统一的绝对路径

def get_project_root()->str:
    current_path = os.path.abspath(__file__)
    current_dir = os.path.dirname(current_path)
    project_root = os.path.dirname(current_dir)
    # print('+++',current_dir,'===', current_path, '----')
    return project_root

def get_abs_path(relative_path):
    return os.path.join(get_project_root(), relative_path)

# if __name__ == "__main__":
#     print(get_abs_path('config/test.py'))

