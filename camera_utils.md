# camera_utils.hpp – Professional Camera Utilities (November 09, 2025)

**High-Performance Camera System for Production-Grade RTX Applications**

The `camera_utils.hpp` header provides a robust, extensible camera framework designed for real-time ray-traced rendering pipelines. Built around the `lazyCam()` eternal singleton, it delivers zero-overhead matrix updates, automatic aspect-ratio handling, and seamless integration with VulkanRenderer and Application contexts.

```cpp
// === INITIALIZATION: Eternal singleton with automatic resize detection ===
Camera* cam = lazyCam(ctx);                  // Thread-safe static instance – no heap allocation after first call
cam->update(dt);                             // Recomputes view/projection matrices – auto-aspect from ctx.width/height

// === CORE MOVEMENT & ROTATION ===
moveCam(cam, forward, right, up, speed * dt);                   // FPS-style translation
rotateCam(cam, yawDelta, pitchDelta);                           // Mouse-look with pitch clamping
zoomCam(cam, scrollOffset);                                     // Smooth FOV adjustment

// === PROFESSIONAL UTILITIES (50+ production-ready tools) ===
rotateCamOrbit(cam, azimuth, elevation, radius, center);        // Third-person / cinematic orbit
shakeCam(cam, shakeController, dt);                             // Configurable screen shake for impacts
headBobCam(cam, speed, dt);                                     // Subtle walking immersion
breathCam(cam, dt);                                             // Natural breathing simulation

// Cinematic spline paths – studio-quality fly-throughs
static CinematicPath path;
path.addKeyframe(0.0f, {0,10,20}, {0,0,0}, 60.0f);
path.addKeyframe(10.0f, {100,50,0}, {0,45,0}, 35.0f);
cinematicCam(cam, path, dt);                                    // Interpolated position/rotation/FOV

// Easing & interpolation
easeCamTo(cam, targetPos, dt, Ease::easeOutCubic);              // Smooth transitions with 20+ easing curves

// Projection variants & factories
OrthoCamera* ortho = lazyOrthoCam(ctx);                         // Auto-scaled orthographic debug camera
Camera* tpCam     = makeThirdPersonCamera(target, distance);    // Instant third-person setup
Camera* droneCam  = makeDroneCamera(position, direction);       // Drone/follow cam

// Stereo / VR support
StereoCamera* stereo = lazyStereoCam(ctx);
stereo->updateStereo(headPose, aspect, fov);                    // Dual-eye rendering ready

// Vulkan integration
uploadCamToUBO(cam, uboBuffer, mappedMemory);                   // One-line UBO update
pushCamConstants(cmd, cam);                                     // Push-constant VP matrix

// StoneKey-secured userdata
void* userPtr = cam->getStonekeyUserData();                     // Encrypted pointer – modder-safe