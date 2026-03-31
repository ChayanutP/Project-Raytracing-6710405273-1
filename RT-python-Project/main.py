import RT_utility as rtu
import RT_camera as rtc
import RT_renderer as rtren
import RT_material as rtm
import RT_scene as rts
import RT_object as rto
import RT_integrator as rti
import RT_texture as rtt
import RT_light as rtl

def renderScene():
    main_camera = rtc.Camera()
    main_camera.aspect_ratio = 16.0/9.0
    main_camera.img_width = 1920 #3840
    main_camera.samples_per_pixel = 1024 #1024
    main_camera.max_depth = 5
    main_camera.vertical_fov = 60

    main_camera.look_from = rtu.Vec3(-2.5, 1.5, 1.5)
    main_camera.look_at = rtu.Vec3(0, 0, -2)
    main_camera.vec_up = rtu.Vec3(0, 1, 0)

    aperture = 0.1
    focus_distance = 5.0
    main_camera.init_camera(aperture, focus_distance)

    # ---------------- Texture ----------------
    tex_sand = rtt.SandTexture(15.0) # ยิ่งเลขเยอะ ทรายยิ่งละเอียด
    mat_sand = rtm.TextureColor(tex_sand)

    tex_eye = rtt.ImageTexture("textures/eye.jpeg")
    mat_eye = rtm.TextureColor(tex_eye)

    tex_pyramid = rtt.ImageTexture("textures/pyramid.jpeg")
    mat_pyramid = rtm.TextureColor(tex_pyramid)

    mat_blood_red = rtm.Blinn(rtu.Color(1, 0.2, 0.2), 0.6, 0.3, 32)
    mat_dark_gray   = rtm.Metal(rtu.Color(0.2, 0.2, 0.2), 0.0)

    light_color = rtu.Color(30, 30, 30) 
    mat_light = rtl.Diffuse_light(light_color)
    # ---------------- Scene ----------------
    world = rts.Scene()

    #ใช้ทรงกลมเป็นพื้น sand  
    world.add_object(rto.Sphere(rtu.Vec3(0, -100.5, -1), 100, mat_sand))

    # ---------------- Main objects ----------------

    #gray border right
    moving1 = rto.Sphere(rtu.Vec3(-1.2, 0.5, 1.5), 0.5, mat_dark_gray)
    moving1.add_moving(rtu.Vec3(-1.25, 0.55, 1.55))
    world.add_object(moving1)

    #red inner left
    world.add_object(rto.Sphere(rtu.Vec3(-1.2, 1.1, -2), 0.3, mat_blood_red))
    
    #eye inner left
    world.add_object(rto.Sphere(rtu.Vec3(-2.3, 1.3, -2.1), 0.2, mat_eye))

    #red border left
    moving2 = rto.Sphere(rtu.Vec3(-2.8, 1, 1.1), 0.4, mat_blood_red)
    moving2.add_moving(rtu.Vec3(-2.85, 1.05, 1.15))
    world.add_object(moving2)

    #eye medium left
    world.add_object(rto.Sphere(rtu.Vec3(-2.2, 0, -0.1), 0.5, mat_eye))

    #eye medium right
    world.add_object(rto.Sphere(rtu.Vec3(-0.6, -0.1), 0.3, mat_eye))

    #eye front right
    world.add_object(rto.Sphere(rtu.Vec3(2, 1.0, -1), 0.5, mat_eye))

    #red inner right 
    world.add_object(rto.Sphere(rtu.Vec3(2.2, 0.1, -0.2), 0.3, mat_blood_red))

    # Pyramid Center 
    top = rtu.Vec3(0, 1.2+(-0.5), -3)
    a = rtu.Vec3(-1, -0.5, -4)
    b = rtu.Vec3(1, -0.5, -4)
    c = rtu.Vec3(1, -0.5, -2)
    d = rtu.Vec3(-1, -0.5, -2)

    world.add_object(rto.Triangle(top, a, b, mat_pyramid))
    world.add_object(rto.Triangle(top, b, c, mat_pyramid))
    world.add_object(rto.Triangle(top, c, d, mat_pyramid))
    world.add_object(rto.Triangle(top, d, a, mat_pyramid))

    #light point
    world.add_object(rto.Sphere(top, 0.1, mat_light))

    #gray medium left 
    world.add_object(rto.Sphere(rtu.Vec3(-2.2, 0.3, -2), 0.3, mat_dark_gray))

    #gray inner right
    world.add_object(rto.Sphere(rtu.Vec3(2.0, 0.3, -2.5), 0.3, mat_dark_gray))

    # ---------------- Render ----------------
    intg = rti.Integrator(bSkyBG=True)
    renderer = rtren.Renderer(main_camera, intg, world)

    renderer.render_parallel()
    renderer.write_img2png('4ktest8.png')


if __name__ == "__main__":
    renderScene()