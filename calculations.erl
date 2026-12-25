-module(calculations).

-import(string, [len/1, concat/2, chr/2, substr/3, str/2, lowercase/1, uppercase/1]).

-export([main/0]).

main() ->
    do_math(5, 4).

do_math(A, B) ->
    % Add
    A + B,
    % subtract
    A - B,
    % multiply
    A * B,
    % divide
    A / B,
    % integer division
    A div B,
    % module (remainder)
    A rem B,
    % raise to the power of x (exponential)
    math:exp(1),
    % logarythm
    math:log(2.718281828459045),
    % common logarythm
    math:log10(1000),
    % second power
    math:pow(10, 2),
    % square root
    math:sqrt(100),
    % random value between 1 and 100
    random:uniform(100).

% There is also: 
% 
% math:sin()
% math:cos()
% math:tan()
% math:asin()
% math:acos()
% math:atan()
% math:sinh()
% math:cosh()
% math:tanh()
% math:asinh()
% math:acosh()
% math:atanh()
% 
% comapre(A, B) ->
%   Age = 18,
%   (Age >= 5) or (Age =< 18).