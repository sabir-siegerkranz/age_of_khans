# the standing body and its bones, saved once from MakeHuman
import bpy,os,sys,json,math,pickle,lzma,numpy as np
from mathutils import Matrix,Vector
_d=pickle.load(lzma.open(os.path.join(os.path.dirname(os.path.abspath(__file__)),'data','body.pkl.xz')))
BV,F,G,bw=_d['BV'],_d['F'],_d['G'],_d['bw']
def h(b):return _d['hd'][b]
def t(b):return _d['tl'][b]
