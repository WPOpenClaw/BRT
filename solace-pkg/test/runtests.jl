using Test

push!(LOAD_PATH, joinpath(@__DIR__, "..", "src"))
using Solace

@testset "Solace.jl" begin
    include("test_block.jl")
    include("test_chain.jl")
    include("test_anchor.jl")
    include("test_author.jl")
    include("test_parse.jl")
end
