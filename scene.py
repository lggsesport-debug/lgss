import bpy, math, os
bpy.ops.object.select_all(action='SELECT'); bpy.ops.object.delete()
bpy.ops.mesh.primitive_plane_add(size=20, location=(0,0,0))
floor=bpy.context.object
m=bpy.data.materials.new("floor"); m.use_nodes=True
m.node_tree.nodes["Principled BSDF"].inputs[0].default_value=(0.05,0.08,0.18,1)
floor.data.materials.append(m)
bpy.ops.mesh.primitive_uv_sphere_add(radius=1, location=(0,0,1.2))
ball=bpy.context.object; bpy.ops.object.shade_smooth()
m=bpy.data.materials.new("yarn"); m.use_nodes=True
bsdf=m.node_tree.nodes["Principled BSDF"]; bsdf.inputs[0].default_value=(1,0.45,0.05,1); bsdf.inputs[2].default_value=0.6
ball.data.materials.append(m)
for i,rot in enumerate([(0.4,0.2,0),(1.2,0.5,0.8),(0.1,1.1,1.6)]):
    bpy.ops.mesh.primitive_torus_add(major_radius=1.0, minor_radius=0.07, location=(0,0,1.2), rotation=rot)
    t=bpy.context.object
    m=bpy.data.materials.new(f"wrap{i}"); m.use_nodes=True
    m.node_tree.nodes["Principled BSDF"].inputs[0].default_value=(1,0.65,0.15,1)
    t.data.materials.append(m); t.parent=ball
scene=bpy.context.scene; scene.frame_start=1; scene.frame_end=150; scene.render.fps=30
for f in range(1,151,15):
    ball.location.z=1.2+abs(math.sin((f-1)/149*math.pi*3))*1.4
    ball.rotation_euler.z=(f-1)/149*math.pi*4
    ball.keyframe_insert("location", frame=f); ball.keyframe_insert("rotation_euler", frame=f)
bpy.ops.object.camera_add(location=(0,-12.5,4.2), rotation=(math.radians(72),0,0))
scene.camera=bpy.context.object
bpy.ops.object.light_add(type='SUN', location=(4,-4,8)); bpy.context.object.data.energy=4
bpy.ops.object.light_add(type='POINT', location=(-4,-3,5)); bpy.context.object.data.energy=300
scene.render.engine='CYCLES'; scene.cycles.samples=32; scene.cycles.device='CPU'; scene.cycles.use_denoising=True
scene.render.resolution_x=540; scene.render.resolution_y=960
scene.render.image_settings.file_format='PNG'
os.makedirs('frames', exist_ok=True)
scene.render.filepath='frames/frame_'
bpy.ops.render.render(animation=True)
print("RENDER_OK")
