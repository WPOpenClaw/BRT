using Test

@testset "SolaceAnchor" begin
    @testset "create and verify anchor" begin
        tmp = mktempdir()
        test_file = joinpath(tmp, "testdoc.md")
        write(test_file, "# Test Document\n\nContent here.\n")

        anchor = SolaceAnchor(test_file; anchor_dir=tmp)
        block = create_anchor(anchor)

        @test isfile(anchor_path(anchor))
        @test isfile(anchor_json_path(anchor))
        @test haskey(block.fields, "CONTENT_HASH")
        @test block.fields["STATUS"] == "ANCHORED"
        @test block.fields["FILE"] == "testdoc.md"

        # Verify — should pass
        valid, details = verify_anchor(anchor)
        @test valid == true
        @test occursin("MATCH", details)

        rm(tmp; recursive=true)
    end

    @testset "detect drift" begin
        tmp = mktempdir()
        test_file = joinpath(tmp, "testdoc.md")
        write(test_file, "Original content")

        anchor = SolaceAnchor(test_file; anchor_dir=tmp)
        create_anchor(anchor)

        # Modify the file
        write(test_file, "Modified content")

        valid, details = verify_anchor(anchor)
        @test valid == false
        @test occursin("DRIFT DETECTED", details)

        rm(tmp; recursive=true)
    end

    @testset "missing anchor file" begin
        tmp = mktempdir()
        test_file = joinpath(tmp, "testdoc.md")
        write(test_file, "Content")

        anchor = SolaceAnchor(test_file; anchor_dir=tmp)
        valid, details = verify_anchor(anchor)
        @test valid == false
        @test occursin("No anchor file found", details)

        rm(tmp; recursive=true)
    end

    @testset "anchor paths" begin
        anchor = SolaceAnchor("/tmp/fake/myfile.md"; anchor_dir="/tmp/fake")
        @test endswith(anchor_path(anchor), "myfile.anchor.solace")
        @test endswith(anchor_json_path(anchor), "myfile.anchor.json")
    end

    @testset "content hash is deterministic" begin
        tmp = mktempdir()
        test_file = joinpath(tmp, "testdoc.md")
        write(test_file, "Deterministic content")

        anchor = SolaceAnchor(test_file; anchor_dir=tmp)
        h1 = compute_content_hash(anchor)
        h2 = compute_content_hash(anchor)
        @test h1 == h2
        @test length(h1) == 64

        rm(tmp; recursive=true)
    end
end
