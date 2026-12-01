import React, { useEffect, useId, useRef, useState } from 'react';
import { Camera, Check, RefreshCw, RotateCcw, Upload, X, AlertCircle } from 'lucide-react';

interface ImagePickerControlProps {
  file: File | null;
  previewUrl: string | null;
  onSelect: (file: File, previewUrl: string) => void;
  onClear: () => void;
  label?: string;
  compact?: boolean;
}

type DialogMode = 'choose' | 'camera' | 'preview';

/**
 * Shared image attachment control offering an explicit Camera vs. Upload chooser
 * backed by a native top-layer <dialog>, WebRTC camera capture, and mobile file fallback.
 */
export const ImagePickerControl: React.FC<ImagePickerControlProps> = ({
  file,
  previewUrl,
  onSelect,
  onClear,
  label = 'Attach Image',
  compact = false,
}) => {
  const titleId = useId();
  const dialogRef = useRef<HTMLDialogElement | null>(null);
  const uploadInputRef = useRef<HTMLInputElement | null>(null);
  const nativeCameraInputRef = useRef<HTMLInputElement | null>(null);
  const videoRef = useRef<HTMLVideoElement | null>(null);
  const streamRef = useRef<MediaStream | null>(null);

  const [mode, setMode] = useState<DialogMode>('choose');
  const [facingMode, setFacingMode] = useState<'environment' | 'user'>('environment');
  const [cameraError, setCameraError] = useState<string | null>(null);
  const [capturedFile, setCapturedFile] = useState<File | null>(null);
  const [capturedUrl, setCapturedUrl] = useState<string | null>(null);
  const [isStartingCamera, setIsStartingCamera] = useState(false);

  const stopCameraStream = () => {
    if (streamRef.current) {
      streamRef.current.getTracks().forEach((track) => track.stop());
      streamRef.current = null;
    }
    if (videoRef.current) {
      videoRef.current.srcObject = null;
    }
  };

  const cleanupCapturedTemp = (keepUrl = false) => {
    if (!keepUrl && capturedUrl) {
      URL.revokeObjectURL(capturedUrl);
    }
    setCapturedFile(null);
    setCapturedUrl(null);
  };

  // Ensure camera hardware & temp URLs release on unmount
  useEffect(() => {
    return () => {
      stopCameraStream();
    };
  }, []);

  // Attach active MediaStream when camera video element mounts
  useEffect(() => {
    if (mode === 'camera' && videoRef.current && streamRef.current) {
      videoRef.current.srcObject = streamRef.current;
    }
  }, [mode]);

  // Progressive enhancement fallback for light-dismiss when dialog `closedby` is unsupported
  useEffect(() => {
    const dialog = dialogRef.current;
    if (!dialog) return;

    const handleClose = () => {
      dialog.returnValue = '';
      stopCameraStream();
      setCameraError(null);
      setIsStartingCamera(false);
    };

    dialog.addEventListener('close', handleClose);

    if ('closedBy' in HTMLDialogElement.prototype) {
      return () => {
        dialog.removeEventListener('close', handleClose);
      };
    }

    let pressedOutside = false;
    const isOutside = (e: PointerEvent) => {
      const rect = dialog.getBoundingClientRect();
      return (
        e.clientX < rect.left ||
        e.clientX > rect.right ||
        e.clientY < rect.top ||
        e.clientY > rect.bottom
      );
    };

    const onPointerDown = (e: PointerEvent) => {
      pressedOutside = isOutside(e);
    };
    const onPointerUp = (e: PointerEvent) => {
      if (pressedOutside && isOutside(e)) {
        dialog.close();
      }
      pressedOutside = false;
    };

    dialog.addEventListener('pointerdown', onPointerDown);
    dialog.addEventListener('pointerup', onPointerUp);

    return () => {
      dialog.removeEventListener('close', handleClose);
      dialog.removeEventListener('pointerdown', onPointerDown);
      dialog.removeEventListener('pointerup', onPointerUp);
    };
  }, []);

  const openChooser = () => {
    setCameraError(null);
    setMode('choose');
    cleanupCapturedTemp(false);
    dialogRef.current?.showModal();
  };

  const closeDialog = () => {
    stopCameraStream();
    cleanupCapturedTemp(false);
    setCameraError(null);
    dialogRef.current?.close();
  };

  const startCamera = async (requestedFacing: 'environment' | 'user' = facingMode) => {
    setCameraError(null);
    if (!navigator.mediaDevices || !navigator.mediaDevices.getUserMedia) {
      setCameraError('Live browser camera is unavailable here. Use your device camera picker or upload a file instead.');
      return;
    }

    setIsStartingCamera(true);
    stopCameraStream();

    try {
      const stream = await navigator.mediaDevices.getUserMedia({
        video: { facingMode: { ideal: requestedFacing } },
        audio: false,
      });
      streamRef.current = stream;
      setFacingMode(requestedFacing);
      setMode('camera');
      if (videoRef.current) {
        videoRef.current.srcObject = stream;
      }
    } catch (err) {
      console.warn('Camera permission/stream error:', err);
      setCameraError('Camera access was blocked or no camera was detected. You can upload an image or use the device camera picker below.');
    } finally {
      setIsStartingCamera(false);
    }
  };

  const handleCaptureFrame = () => {
    const video = videoRef.current;
    if (!video || !video.videoWidth || !video.videoHeight) return;

    const canvas = document.createElement('canvas');
    canvas.width = video.videoWidth;
    canvas.height = video.videoHeight;
    const ctx = canvas.getContext('2d');
    if (!ctx) return;

    ctx.drawImage(video, 0, 0, canvas.width, canvas.height);
    canvas.toBlob(
      (blob) => {
        if (!blob) return;
        const captureFile = new File([blob], `camera-photo-${Date.now()}.jpg`, {
          type: 'image/jpeg',
        });
        const url = URL.createObjectURL(captureFile);
        stopCameraStream();
        setCapturedFile(captureFile);
        setCapturedUrl(url);
        setMode('preview');
      },
      'image/jpeg',
      0.92
    );
  };

  const handleConfirmCapture = () => {
    if (!capturedFile || !capturedUrl) return;
    if (previewUrl) URL.revokeObjectURL(previewUrl);
    onSelect(capturedFile, capturedUrl);
    cleanupCapturedTemp(true);
    dialogRef.current?.close();
  };

  const handleFileChange = (e: React.ChangeEvent<HTMLInputElement>) => {
    const picked = e.target.files?.[0];
    if (!picked) return;
    if (previewUrl) URL.revokeObjectURL(previewUrl);
    const url = URL.createObjectURL(picked);
    onSelect(picked, url);
    e.target.value = '';
    closeDialog();
  };

  const handleRemoveSelected = () => {
    if (previewUrl) URL.revokeObjectURL(previewUrl);
    onClear();
  };

  return (
    <>
      <button
        type="button"
        onClick={openChooser}
        className={
          compact
            ? 'w-full flex items-center justify-center gap-1.5 p-2 bg-white border border-slate-200 hover:bg-slate-50 rounded-xl text-[11px] text-slate-600 cursor-pointer truncate transition-colors'
            : 'w-full flex items-center justify-center gap-2 p-2.5 bg-white border border-slate-200 rounded-xl text-xs text-slate-600 hover:bg-slate-50 cursor-pointer transition-colors'
        }
      >
        <Camera size={compact ? 13 : 14} className={compact ? 'text-slate-400 shrink-0' : 'text-slate-500 shrink-0'} />
        <span className="truncate">{file ? file.name : label}</span>
      </button>

      {previewUrl && (
        <div className={`relative mt-2 rounded-xl overflow-hidden border border-slate-200 ${compact ? 'w-16 h-16' : 'w-24 h-24'}`}>
          <img src={previewUrl} alt="Selected attachment preview" className="w-full h-full object-cover" />
          <button
            type="button"
            aria-label="Remove attached image"
            onClick={handleRemoveSelected}
            className="absolute top-1 right-1 bg-black/70 hover:bg-black text-white rounded-full p-0.5 cursor-pointer"
          >
            <X size={compact ? 10 : 12} />
          </button>
        </div>
      )}

      {/* Hidden inputs for Upload from Device vs Mobile Native Camera fallback */}
      <input
        ref={uploadInputRef}
        type="file"
        accept="image/*"
        className="hidden"
        onChange={handleFileChange}
      />
      <input
        ref={nativeCameraInputRef}
        type="file"
        accept="image/*"
        capture="environment"
        className="hidden"
        onChange={handleFileChange}
      />

      {/* Native top-layer modal dialog (scoped inner wrapper avoids setting display on <dialog>) */}
      <dialog
        ref={dialogRef}
        aria-labelledby={titleId}
        {...({ closedby: 'any' } as Record<string, string>)}
        className="p-0 rounded-2xl bg-transparent max-w-md w-[calc(100%-2rem)] shadow-2xl border-0 m-auto"
      >
        <div className="bg-white rounded-2xl border border-slate-200 overflow-hidden text-slate-900">
          <div className="px-5 py-3.5 border-b border-slate-100 flex items-center justify-between">
            <h1 id={titleId} className="text-sm font-bold text-slate-900">
              {mode === 'choose' && 'Attach Photo'}
              {mode === 'camera' && 'Take Photo'}
              {mode === 'preview' && 'Review Photo'}
            </h1>
            <button
              type="button"
              aria-label="Close photo dialog"
              onClick={closeDialog}
              className="p-1 text-slate-400 hover:text-slate-700 hover:bg-slate-100 rounded-lg cursor-pointer"
            >
              <X size={16} />
            </button>
          </div>

          <div className="p-5 space-y-4">
            {cameraError && (
              <div className="p-3 rounded-xl bg-amber-50 border border-amber-200 text-xs text-amber-900 flex items-start gap-2">
                <AlertCircle size={15} className="text-amber-600 shrink-0 mt-0.5" />
                <div className="space-y-2">
                  <p>{cameraError}</p>
                  <button
                    type="button"
                    onClick={() => nativeCameraInputRef.current?.click()}
                    className="px-2.5 py-1 bg-amber-200 hover:bg-amber-300 text-amber-950 font-semibold rounded-lg text-[11px] cursor-pointer"
                  >
                    Open Device Camera Picker
                  </button>
                </div>
              </div>
            )}

            {mode === 'choose' && (
              <div className="grid grid-cols-2 gap-3">
                <button
                  type="button"
                  autoFocus
                  disabled={isStartingCamera}
                  onClick={() => startCamera('environment')}
                  className="flex flex-col items-center justify-center gap-2 p-5 rounded-2xl border-2 border-blue-200 bg-blue-50/70 hover:bg-blue-100/70 hover:border-blue-400 text-blue-900 transition-all cursor-pointer disabled:opacity-60"
                >
                  <div className="w-11 h-11 rounded-full bg-blue-600 text-white flex items-center justify-center shadow-sm">
                    {isStartingCamera ? <RefreshCw size={20} className="animate-spin" /> : <Camera size={20} />}
                  </div>
                  <div className="text-center">
                    <div className="text-xs font-bold">Take Photo</div>
                    <div className="text-[11px] text-blue-700/80">Use camera</div>
                  </div>
                </button>

                <button
                  type="button"
                  onClick={() => uploadInputRef.current?.click()}
                  className="flex flex-col items-center justify-center gap-2 p-5 rounded-2xl border-2 border-slate-200 bg-slate-50/70 hover:bg-slate-100 hover:border-slate-300 text-slate-900 transition-all cursor-pointer"
                >
                  <div className="w-11 h-11 rounded-full bg-slate-800 text-white flex items-center justify-center shadow-sm">
                    <Upload size={20} />
                  </div>
                  <div className="text-center">
                    <div className="text-xs font-bold">Upload Image</div>
                    <div className="text-[11px] text-slate-500">Choose from device</div>
                  </div>
                </button>
              </div>
            )}

            {mode === 'camera' && (
              <div className="space-y-3">
                <div className="relative rounded-xl overflow-hidden bg-slate-950 aspect-video border border-slate-200">
                  <video
                    ref={videoRef}
                    autoPlay
                    playsInline
                    muted
                    className="w-full h-full object-cover"
                  />
                </div>
                <div className="flex items-center justify-between gap-2">
                  <button
                    type="button"
                    onClick={() => startCamera(facingMode === 'environment' ? 'user' : 'environment')}
                    className="px-3 py-2 rounded-xl border border-slate-200 hover:bg-slate-50 text-xs font-semibold text-slate-700 inline-flex items-center gap-1.5 cursor-pointer"
                  >
                    <RotateCcw size={14} />
                    <span>Flip</span>
                  </button>
                  <div className="flex items-center gap-2">
                    <button
                      type="button"
                      onClick={() => {
                        stopCameraStream();
                        setMode('choose');
                      }}
                      className="px-3 py-2 rounded-xl text-xs font-semibold text-slate-600 hover:bg-slate-100 cursor-pointer"
                    >
                      Back
                    </button>
                    <button
                      type="button"
                      autoFocus
                      onClick={handleCaptureFrame}
                      className="px-4 py-2 rounded-xl bg-blue-600 hover:bg-blue-700 text-white text-xs font-bold inline-flex items-center gap-1.5 shadow-sm cursor-pointer"
                    >
                      <Camera size={14} />
                      <span>Capture</span>
                    </button>
                  </div>
                </div>
              </div>
            )}

            {mode === 'preview' && capturedUrl && (
              <div className="space-y-3">
                <div className="rounded-xl overflow-hidden bg-slate-100 aspect-video border border-slate-200">
                  <img src={capturedUrl} alt="Captured camera snapshot" className="w-full h-full object-cover" />
                </div>
                <div className="flex items-center justify-end gap-2">
                  <button
                    type="button"
                    onClick={() => {
                      cleanupCapturedTemp(false);
                      startCamera(facingMode);
                    }}
                    className="px-3.5 py-2 rounded-xl border border-slate-200 hover:bg-slate-50 text-xs font-semibold text-slate-700 inline-flex items-center gap-1.5 cursor-pointer"
                  >
                    <RotateCcw size={14} />
                    <span>Retake</span>
                  </button>
                  <button
                    type="button"
                    autoFocus
                    onClick={handleConfirmCapture}
                    className="px-4 py-2 rounded-xl bg-emerald-600 hover:bg-emerald-700 text-white text-xs font-bold inline-flex items-center gap-1.5 shadow-sm cursor-pointer"
                  >
                    <Check size={14} />
                    <span>Use Photo</span>
                  </button>
                </div>
              </div>
            )}
          </div>
        </div>
      </dialog>
    </>
  );
};

export default ImagePickerControl;
