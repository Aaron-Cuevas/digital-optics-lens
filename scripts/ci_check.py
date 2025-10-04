import bpy, sys
out = "out/ci_render_"
argv = sys.argv
if "--" in argv and len(argv) > argv.index("--")+1:
    out = argv[argv.index("--")+1]
bpy.ops.wm.read_factory_settings(use_empty=True)
bpy.ops.mesh.primitive_cylinder_add(radius=0.02, depth=2.0, location=(-1.0,0,0))
cyl = bpy.context.object; cyl.rotation_euler[1] = 1.5708
mat = bpy.data.materials.new("LaserEmission"); mat.use_nodes=True
emis = mat.node_tree.nodes.new("ShaderNodeEmission"); emis.inputs["Strength"].default_value = 30.0
mat.node_tree.links.new(emis.outputs["Emission"], mat.node_tree.nodes["Material Output"].inputs["Surface"])
cyl.data.materials.append(mat)
bpy.ops.mesh.primitive_plane_add(size=2, location=(1.5,0,0))
bpy.ops.object.camera_add(location=(0,-3.0,0.6)); cam=bpy.context.object; cam.data.lens=50; cam.rotation_euler=(1.35,0,1.57)
bpy.context.scene.camera = cam
bpy.ops.object.light_add(type='AREA', location=(0,-2,2))
bpy.context.scene.render.engine='CYCLES'
bpy.context.scene.render.image_settings.file_format='PNG'
bpy.context.scene.frame_set(1)
bpy.context.scene.render.filepath=f"//{out}"
bpy.ops.render.render(write_still=True)
