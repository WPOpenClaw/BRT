#!/usr/bin/env julia
"""
solace — CLI for .solace chain and anchor management

Commands:
    solace anchor <file> [--dir DIR]
    solace verify-anchor <file> [--dir DIR]
    solace verify-chain <chain-file>
    solace author-anchor <orcid> <name> [--github GH] [--dir DIR]
    solace verify-author <orcid> <name> [--github GH] [--dir DIR]
    solace inspect <file>
"""

# Add the parent directory's src/ to LOAD_PATH so Solace can be found
push!(LOAD_PATH, joinpath(@__DIR__, "..", "src"))

using Solace

function parse_flag(args, flag; has_value=true)
    for (i, arg) in enumerate(args)
        if arg == flag
            if has_value && i < length(args)
                return (splice!(args, i:i+1)[2],)
            elseif !has_value
                splice!(args, i:i)
                return (true,)
            end
        end
    end
    return nothing
end

function print_usage()
    println("""
    Usage: julia solace.jl <command> [arguments]

    Commands:
      anchor <file> [--dir DIR]                   Create anchor for a file
      verify-anchor <file> [--dir DIR]            Verify file against its anchor
      verify-chain <chain-file>                   Verify a .solace chain
      author-anchor <orcid> <name> [--github GH] [--dir DIR]
                                                  Create author identity anchor
      verify-author <orcid> <name> [--github GH] [--dir DIR]
                                                  Verify author identity anchor
      inspect <file>                              Inspect a .solace file
    """)
end

function main(args=ARGS)
    args = collect(String, args)

    if isempty(args) || args[1] in ("-h", "--help", "help")
        print_usage()
        return 0
    end

    command = popfirst!(args)

    if command == "anchor"
        isempty(args) && (println(stderr, "Error: missing file argument"); return 1)
        file = popfirst!(args)
        dir_flag = parse_flag(args, "--dir")
        dir = dir_flag !== nothing ? dir_flag[1] : nothing
        a = SolaceAnchor(file; anchor_dir=dir)
        block = create_anchor(a)
        println("Anchor created: $(anchor_path(a))")
        println("Content hash: $(block.fields["CONTENT_HASH"])")
        println(render(block))
        return 0

    elseif command == "verify-anchor"
        isempty(args) && (println(stderr, "Error: missing file argument"); return 1)
        file = popfirst!(args)
        dir_flag = parse_flag(args, "--dir")
        dir = dir_flag !== nothing ? dir_flag[1] : nothing
        a = SolaceAnchor(file; anchor_dir=dir)
        valid, details = verify_anchor(a)
        println("$(valid ? "VALID" : "INVALID"): $details")
        return valid ? 0 : 1

    elseif command == "verify-chain"
        isempty(args) && (println(stderr, "Error: missing chain file argument"); return 1)
        chain_file = popfirst!(args)
        chain = load_chain(chain_file)
        valid, errors = verify_all(chain)
        println("Chain: $(chain_id(chain))")
        println("Blocks: $(length(chain.blocks))")
        println("Integrity: $(valid ? "VALID" : "BROKEN")")
        for err in errors
            println("  ERROR: $err")
        end
        return valid ? 0 : 1

    elseif command == "author-anchor"
        length(args) < 2 && (println(stderr, "Error: requires <orcid> <name>"); return 1)
        orcid = popfirst!(args)
        name = popfirst!(args)
        gh_flag = parse_flag(args, "--github")
        dir_flag = parse_flag(args, "--dir")
        gh = gh_flag !== nothing ? gh_flag[1] : nothing
        dir = dir_flag !== nothing ? dir_flag[1] : nothing
        a = SolaceAuthorAnchor(orcid, name; github=gh, anchor_dir=dir)
        block = create_author_anchor(a)
        println("Author anchor created: $(author_anchor_path(a))")
        println("  Author: $name")
        println("  ORCID:  $orcid")
        println("  URI:    $(orcid_uri(a))")
        if gh !== nothing
            println("  GitHub: $gh")
        end
        println("  Identity hash: $(block.fields["IDENTITY_HASH"])")
        println()
        println(render(block))
        return 0

    elseif command == "verify-author"
        length(args) < 2 && (println(stderr, "Error: requires <orcid> <name>"); return 1)
        orcid = popfirst!(args)
        name = popfirst!(args)
        gh_flag = parse_flag(args, "--github")
        dir_flag = parse_flag(args, "--dir")
        gh = gh_flag !== nothing ? gh_flag[1] : nothing
        dir = dir_flag !== nothing ? dir_flag[1] : nothing
        a = SolaceAuthorAnchor(orcid, name; github=gh, anchor_dir=dir)
        valid, details = verify_author_anchor(a)
        println("$(valid ? "VALID" : "INVALID"): $details")
        return valid ? 0 : 1

    elseif command == "inspect"
        isempty(args) && (println(stderr, "Error: missing file argument"); return 1)
        file = popfirst!(args)
        inspect_file(file)
        return 0

    else
        println(stderr, "Unknown command: $command")
        print_usage()
        return 1
    end
end

exit(main())
