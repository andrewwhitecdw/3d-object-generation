import unittest
from unittest.mock import patch

from blender.asset_importer import _import_obj


class TestObjImporterVersionFallback(unittest.TestCase):
    '''Regression test for the OBJ operator compatibility shim.'''

    def test_legacy_operator_used_before_blender_4_2(self):
        with patch('blender.asset_importer.bpy') as bpy_mock:
            bpy_mock.app.version = (3, 6, 0)
            _import_obj('/path/to/model.obj')
            bpy_mock.ops.import_scene.obj.assert_called_once_with(filepath='/path/to/model.obj')
            bpy_mock.ops.wm.obj_import.assert_not_called()

    def test_new_operator_used_on_blender_4_2(self):
        with patch('blender.asset_importer.bpy') as bpy_mock:
            bpy_mock.app.version = (4, 2, 0)
            _import_obj('/path/to/model.obj')
            bpy_mock.ops.wm.obj_import.assert_called_once_with(filepath='/path/to/model.obj')
            bpy_mock.ops.import_scene.obj.assert_not_called()

    def test_new_operator_used_after_blender_4_2(self):
        with patch('blender.asset_importer.bpy') as bpy_mock:
            bpy_mock.app.version = (4, 3, 1)
            _import_obj('/path/to/model.obj')
            bpy_mock.ops.wm.obj_import.assert_called_once_with(filepath='/path/to/model.obj')
            bpy_mock.ops.import_scene.obj.assert_not_called()


if __name__ == '__main__':
