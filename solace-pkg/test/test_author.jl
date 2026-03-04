using Test

@testset "SolaceAuthorAnchor" begin
    @testset "create and verify" begin
        tmp = mktempdir()
        author = SolaceAuthorAnchor("0000-0002-1234-5678", "Jane Doe";
            github="janedoe", anchor_dir=tmp)

        block = create_author_anchor(author)
        @test isfile(author_anchor_path(author))
        @test isfile(author_anchor_json_path(author))
        @test block.fields["AUTHOR"] == "Jane Doe"
        @test block.fields["ORCID"] == "0000-0002-1234-5678"
        @test block.fields["ORCID_URI"] == "https://orcid.org/0000-0002-1234-5678"
        @test block.fields["AUTHOR_GITHUB"] == "janedoe"
        @test haskey(block.fields, "IDENTITY_HASH")

        valid, details = verify_author_anchor(author)
        @test valid == true
        @test occursin("MATCH", details)

        rm(tmp; recursive=true)
    end

    @testset "detect identity tampering" begin
        tmp = mktempdir()
        author = SolaceAuthorAnchor("0000-0002-1234-5678", "Jane Doe";
            github="janedoe", anchor_dir=tmp)
        create_author_anchor(author)

        # Try to verify with wrong name
        fake = SolaceAuthorAnchor("0000-0002-1234-5678", "John Fake";
            github="janedoe", anchor_dir=tmp)
        valid, details = verify_author_anchor(fake)
        @test valid == false
        @test occursin("MISMATCH", details)

        rm(tmp; recursive=true)
    end

    @testset "without github" begin
        tmp = mktempdir()
        author = SolaceAuthorAnchor("0000-0002-1234-5678", "Jane Doe";
            anchor_dir=tmp)
        block = create_author_anchor(author)

        @test !haskey(block.fields, "AUTHOR_GITHUB")
        @test block.fields["AUTHOR"] == "Jane Doe"

        valid, _ = verify_author_anchor(author)
        @test valid == true

        rm(tmp; recursive=true)
    end

    @testset "orcid_uri" begin
        author = SolaceAuthorAnchor("0000-0002-1234-5678", "Test";
            anchor_dir="/tmp")
        @test orcid_uri(author) == "https://orcid.org/0000-0002-1234-5678"
    end

    @testset "identity_hash is deterministic" begin
        author = SolaceAuthorAnchor("0000-0002-1234-5678", "Jane Doe";
            github="janedoe", anchor_dir="/tmp")
        h1 = identity_hash(author)
        h2 = identity_hash(author)
        @test h1 == h2
        @test length(h1) == 64
    end

    @testset "author_fields" begin
        author = SolaceAuthorAnchor("0000-0002-1234-5678", "Jane Doe";
            github="janedoe", anchor_dir="/tmp")
        fields = author_fields(author)
        @test fields["AUTHOR"] == "Jane Doe"
        @test fields["ORCID"] == "0000-0002-1234-5678"
        @test fields["ORCID_URI"] == "https://orcid.org/0000-0002-1234-5678"
        @test fields["AUTHOR_GITHUB"] == "janedoe"
    end

    @testset "missing anchor" begin
        tmp = mktempdir()
        author = SolaceAuthorAnchor("0000-0002-1234-5678", "Jane Doe";
            anchor_dir=tmp)
        valid, details = verify_author_anchor(author)
        @test valid == false
        @test occursin("No author anchor file found", details)
        rm(tmp; recursive=true)
    end
end
