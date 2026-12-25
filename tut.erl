-module(tut).

-import(string, [length/1, concat/2, slice/3, lowercase/1, uppercase/1]).

-export([hello_world/0,add/2,add/3]).

hello_world() ->
    io:fwrite("Hello World\n").

add(A,B) ->
    hello_world(),
    A + B.

add(A,B,C) ->
    hello_world(),
    A + B + C.