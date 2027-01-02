import numpy as np,cv2,onnxruntime as ort
def sess(n=1):
    o=ort.SessionOptions(); o.intra_op_num_threads=n; return ort.InferenceSession("/tmp/claude-0/s/738573685210/scratchpad/lf/m2/isnet-general-use.onnx",o)
def matte(s,bgr,size=1024):
    h,w=bgr.shape[:2]; x=cv2.resize(bgr,(size,size),interpolation=cv2.INTER_AREA)[:,:,::-1].astype(np.float32)/255-.5
    y=s.run(None,{s.get_inputs()[0].name:x.transpose(2,0,1)[None].astype(np.float32)})[0][0,0]
    y=(y-y.min())/(y.max()-y.min()+1e-6); return cv2.resize(y,(w,h),interpolation=cv2.INTER_CUBIC).clip(0,1)
