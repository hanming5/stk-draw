// Publication screenshot helpers, loaded only when PUBLICATION_MODE is on (settings/config.py).
// Run them in the browser console, with a view id of "graph-view", "mol-view" or "bb-view":
//
//   stk_draw.shot("graph-view")                  save the view as a 4x PNG
//   stk_draw.shot("mol-view", 6)                 or at another scale
//   stk_draw.saveCamera("graph-view", "front")   remember the camera under a name
//   stk_draw.restoreCamera("graph-view", "front") put the camera back
//   stk_draw.listCameras()                       names of the saved cameras
//
// Saved cameras are kept in localStorage, so they survive page reloads.
// Restore a camera after building, since a rebuild resets it, and turn
// camera sync off first, or the other view moves too.
(() => {
    if (!window.stk_draw) {
        window.stk_draw = {};
    }

    const STORAGE_KEY = "stk_draw.publicationCameras";

    function getView(id) {
        const view = window.stk_draw.getVtkView(id);
        if (!view) {
            throw new Error(`No VTK view with id "${id}"`);
        }
        return view;
    }

    function loadCameras() {
        return JSON.parse(localStorage.getItem(STORAGE_KEY) || "{}");
    }

    // Render the view at scale times its size, download it as a PNG and
    // restore the size. Rendering large and shrinking later also smooths edges.
    // The browser caps a WebGL canvas's pixels (about 33 million in Chrome) and
    // past that silently draws into a smaller buffer, which crops the image
    // off center, so the size is lowered to the largest one that fits.
    window.stk_draw.shot = async function (id, scale = 4, filename = null) {
        const view = getView(id);
        const glWindow = view.openglRenderWindow;
        const gl = glWindow.getContext();
        const [width, height] = glWindow.getSize();
        let [bigWidth, bigHeight] = [Math.round(width * scale), Math.round(height * scale)];
        let dataUrl;
        try {
            glWindow.setSize(bigWidth, bigHeight);
            view.renderWindow.render();
            const fit = Math.min(gl.drawingBufferWidth / bigWidth, gl.drawingBufferHeight / bigHeight);
            if (fit < 1) {
                [bigWidth, bigHeight] = [Math.floor(bigWidth * fit), Math.floor(bigHeight * fit)];
                console.warn(
                    `Scale ${scale} is past the browser's canvas limit, so the shot is `
                    + `${bigWidth} x ${bigHeight} (scale ${(bigWidth / width).toFixed(1)})`
                );
                glWindow.setSize(bigWidth, bigHeight);
                view.renderWindow.render();
            }
            [dataUrl] = await Promise.all(view.renderWindow.captureImages("image/png"));
        } finally {
            glWindow.setSize(width, height);
            view.renderWindow.render();
        }
        const link = document.createElement("a");
        link.href = dataUrl;
        link.download = filename || `${id}@${scale}x.png`;
        link.click();
        return `${bigWidth} x ${bigHeight}`;
    };

    // Save the view's camera under a name and return it as JSON
    window.stk_draw.saveCamera = function (id, name = "default") {
        const camera = getView(id).renderer.getActiveCamera();
        const saved = {
            position: camera.getPosition().slice(),
            focalPoint: camera.getFocalPoint().slice(),
            viewUp: camera.getViewUp().slice(),
            parallelScale: camera.getParallelScale(),
            parallelProjection: camera.getParallelProjection(),
        };
        const cameras = loadCameras();
        cameras[name] = saved;
        localStorage.setItem(STORAGE_KEY, JSON.stringify(cameras));
        return JSON.stringify(saved);
    };

    // Restore a camera saved by name, or from a camera object or its JSON
    window.stk_draw.restoreCamera = function (id, saved = "default") {
        if (typeof saved === "string") {
            saved = saved.trim().startsWith("{") ? JSON.parse(saved) : loadCameras()[saved];
        }
        if (!saved) {
            throw new Error("No saved camera by that name; see stk_draw.listCameras()");
        }
        const view = getView(id);
        const camera = view.renderer.getActiveCamera();
        if (saved.parallelProjection !== camera.getParallelProjection()) {
            console.warn("Camera was saved with a different projection, so the zoom will differ");
        }
        camera.setPosition(...saved.position);
        camera.setFocalPoint(...saved.focalPoint);
        camera.setViewUp(...saved.viewUp);
        camera.setParallelScale(saved.parallelScale);
        view.renderer.resetCameraClippingRange();
        view.renderWindow.render();
    };

    window.stk_draw.listCameras = function () {
        return Object.keys(loadCameras());
    };
})();
