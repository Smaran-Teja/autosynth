from synth.lib.synth import synth, synth_start, synthdepend, specifies





#b: [a]
#c: [b]
#d: [b, c]
#e: [d]

def a():
    '''
    '''


@synth()
@synthdepend(a)
def b():
    '''
    '''


@synth()
@synthdepend(b)
def c():
    '''
    '''



@synth()
@synthdepend(b)
@synthdepend(c)
def d():
    ''''''


@synth()
@synthdepend(d)
def e():
    '''
    '''



synth_start(globals())
